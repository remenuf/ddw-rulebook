#!/usr/bin/env python3
"""Servidor local da Análise Cega — Banco de Efeitos DDW.

Sem dependências externas. Serve a interface (index.html), persiste o estado
em estado.json e mantém um CSV atualizado no computador a cada mudança.

Uso:
    python3 app.py                 # 0.0.0.0:8765
    python3 app.py --port 9000
    python3 app.py --host 127.0.0.1
    python3 app.py --csv ~/Sync/avaliacao-efeitos.csv
    python3 app.py --no-csv
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import tempfile
import threading
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import catalogo

HERE = Path(__file__).resolve().parent
MAX_BODY = 8 * 1024 * 1024  # 8 MB é muito mais do que o estado real precisa

EMPTY_STATE = {
    "ratings": {},
    "notes": {},
    "order": [],
    "selectedId": "",
    "activeLens": "bal",
    "showDist": False,
    "updatedAt": None,
}


def lan_addresses() -> list[str]:
    """Endereços IPv4 não-loopback desta máquina, para imprimir a URL do celular."""
    found: list[str] = []
    try:
        hostname = socket.gethostname()
        for info in socket.getaddrinfo(hostname, None, socket.AF_INET):
            ip = info[4][0]
            if ip and not ip.startswith("127.") and ip not in found:
                found.append(ip)
    except OSError:
        pass
    if not found:
        # truque de rota: não envia pacote, só descobre a interface usada
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect(("8.8.8.8", 80))
                ip = s.getsockname()[0]
                if ip and not ip.startswith("127."):
                    found.append(ip)
        except OSError:
            pass
    return found


def atomic_write(path: Path, text: str) -> None:
    """Grava em arquivo temporário e troca com os.replace (troca atômica)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="." + path.stem + "-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


class Handler(SimpleHTTPRequestHandler):
    state_path: Path = HERE / "estado.json"
    csv_path: Path | None = HERE / "avaliacao-ao-vivo.csv"
    _save_lock = threading.Lock()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(HERE), **kwargs)

    # ---------- utilidades ----------

    def _json(self, payload: object, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _error(self, status: int, message: str) -> None:
        self._json({"ok": False, "error": message}, status)

    def _read_state(self) -> dict:
        try:
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (FileNotFoundError, OSError, ValueError):
            return dict(EMPTY_STATE)
        return data if isinstance(data, dict) else dict(EMPTY_STATE)

    def _write_csv(self, data: dict) -> None:
        """Reescreve o CSV ao vivo; falha aqui não derruba o salvamento."""
        if self.csv_path is None:
            return
        atomic_write(self.csv_path, catalogo.gerar_csv(data))

    # ---------- rotas ----------

    def do_GET(self) -> None:  # noqa: N802 (API do http.server)
        route = self.path.split("?")[0]

        if route == "/api/state":
            self._json(self._read_state())
            return

        if route == "/api/status":
            self._json({
                "ok": True,
                "state": str(self.state_path),
                "csv": str(self.csv_path) if self.csv_path else None,
                "catalogo": str(catalogo.CATALOGO),
            })
            return

        if route == "/api/export.csv":
            if self.csv_path is None:
                self._error(HTTPStatus.NOT_FOUND, "CSV desativado (--no-csv)")
                return
            try:
                text = catalogo.gerar_csv(self._read_state())
            except OSError as exc:
                self._error(HTTPStatus.INTERNAL_SERVER_ERROR, f"falha ao gerar: {exc}")
                return
            body = text.lstrip("\ufeff").encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="avaliacao-efeitos.csv"')
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return

        if route == "/api/export.json":
            try:
                texto = json.dumps(
                    catalogo.montar_json(self._read_state()),
                    ensure_ascii=False,
                    indent=1,
                )
            except OSError as exc:
                self._error(HTTPStatus.INTERNAL_SERVER_ERROR, f"falha ao gerar: {exc}")
                return
            body = (texto + "\n").encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="avaliacao-efeitos.json"')
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return

        # não servir o arquivo de estado nem dotfiles
        if route == "/" + self.state_path.name or route.startswith("/."):
            self._error(HTTPStatus.NOT_FOUND, "rota inexistente")
            return
        if route in ("/", "/index.html"):
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        if self.path.split("?")[0] != "/api/state":
            self._error(HTTPStatus.NOT_FOUND, "rota inexistente")
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            self._error(HTTPStatus.BAD_REQUEST, "Content-Length inválido")
            return
        if length <= 0:
            self._error(HTTPStatus.BAD_REQUEST, "corpo vazio")
            return
        if length > MAX_BODY:
            self._error(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "corpo grande demais")
            return
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            self._error(HTTPStatus.BAD_REQUEST, "JSON inválido")
            return
        if not isinstance(data, dict):
            self._error(HTTPStatus.BAD_REQUEST, "o estado deve ser um objeto JSON")
            return
        for key in ("ratings", "notes"):
            if key in data and not isinstance(data[key], dict):
                self._error(HTTPStatus.BAD_REQUEST, f"'{key}' deve ser um objeto")
                return

        try:
            with self._save_lock:  # estado e CSV sempre saem do mesmo retrato
                atomic_write(
                    self.state_path,
                    json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                )
                resposta = {"ok": True, "savedAt": data.get("updatedAt")}
                try:
                    self._write_csv(data)
                    if self.csv_path is not None:
                        resposta["csv"] = str(self.csv_path)
                except OSError as exc:
                    # o estado já foi salvo; o CSV é um espelho, então só avisamos
                    resposta["warning"] = f"estado salvo, mas o CSV falhou: {exc}"
        except OSError as exc:
            self._error(HTTPStatus.INTERNAL_SERVER_ERROR, f"falha ao gravar: {exc}")
            return

        self._json(resposta)

    def end_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("  %s — %s\n" % (self.address_string(), fmt % args))


def main() -> None:
    parser = argparse.ArgumentParser(description="Análise Cega — servidor local")
    parser.add_argument("--host", default="0.0.0.0", help="interface (padrão: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8765, help="porta (padrão: 8765)")
    parser.add_argument(
        "--state",
        default=str(HERE / "estado.json"),
        help="arquivo de estado (padrão: estado.json ao lado do app)",
    )
    parser.add_argument(
        "--csv",
        default=str(HERE / "avaliacao-ao-vivo.csv"),
        help="CSV atualizado a cada mudança (padrão: avaliacao-ao-vivo.csv)",
    )
    parser.add_argument("--no-csv", action="store_true", help="não gravar o CSV ao vivo")
    args = parser.parse_args()

    Handler.state_path = Path(args.state).expanduser().resolve()
    Handler.csv_path = None if args.no_csv else Path(args.csv).expanduser().resolve()

    try:
        server = ThreadingHTTPServer((args.host, args.port), Handler)
    except OSError as exc:
        raise SystemExit(f"não consegui abrir {args.host}:{args.port} — {exc}")

    # garante o CSV já na largada, refletindo o estado que existir
    if Handler.csv_path:
        try:
            atual = json.loads(Handler.state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            atual = dict(EMPTY_STATE)
        try:
            atomic_write(Handler.csv_path, catalogo.gerar_csv(atual if isinstance(atual, dict) else {}))
        except OSError as exc:
            print(f"  aviso: não consegui gerar o CSV inicial — {exc}", file=sys.stderr)

    print("\n  Análise Cega — Banco de Efeitos DDW")
    print(f"  estado: {Handler.state_path}")
    if Handler.csv_path:
        print(f"  csv:    {Handler.csv_path}  (reescrito a cada mudança)")
    else:
        print("  csv:    desativado (--no-csv)")
    print(f"  local:  http://127.0.0.1:{args.port}/")
    if args.host in ("0.0.0.0", ""):
        for ip in lan_addresses():
            print(f"  rede:   http://{ip}:{args.port}/")
    else:
        print(f"  rede:   http://{args.host}:{args.port}/")
    print("  Ctrl+C para parar.\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  encerrando…")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

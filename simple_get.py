import socket

HOST = "0.0.0.0"
PORT = 8080


def handle_connection(conn):
    try:
        data = conn.recv(4096)
        if not data:
            return
        first_line = data.split(b"\r\n", 1)[0].decode("iso-8859-1", errors="ignore")
        # first_line: "GET /hello HTTP/1.1"
        parts = first_line.split()
        if len(parts) < 2:
            return
        method, path = parts[0], parts[1]
        if method != "GET":
            body = "Method Not Allowed\n".encode("utf-8")
            header = (f"HTTP/1.0 405 Method Not Allowed\r\n"
                      f"Content-Type: text/plain; charset=utf-8\r\n"
                      f"Content-Length: {len(body)}\r\n\r\n").encode("utf-8")
            conn.sendall(header + body)
            print(header)
            return

        if path == "/":
            body = "Hello - this is the root!\n".encode("utf-8")
        elif path == "/hello":
            body = "Hello world!\n".encode("utf-8")
        else:
            body = "Not Found\n".encode("utf-8")
            header = (f"HTTP/1.0 404 Not Found\r\n"
                      f"Content-Type: text/plain; charset=utf-8\r\n"
                      f"Content-Length: {len(body)}\r\n\r\n").encode("utf-8")
            conn.sendall(header + body)
            return

        # send 200 OK
        header = (f"HTTP/1.0 200 OK\r\n"
                  f"Content-Type: text/plain; charset=utf-8\r\n"
                  f"Content-Length: {len(body)}\r\n\r\n").encode("utf-8")
        conn.sendall(header + body)

    finally:
        conn.close()


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"Listening on http ://{HOST}:{PORT} ... (Ctrl+C to stop)")
        while True:
            conn, addr = s.accept()
            handle_connection(conn)


if __name__ == "__main__":
    main()

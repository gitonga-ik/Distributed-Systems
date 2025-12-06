import select
import multiprocessing
import logging
import socket
from rpc_server_stub import rpc_stub

logging.basicConfig(
    filename="rpc_server.log",
    format="%(levelname)s - %(asctime)s: %(message)s",
    datefmt="%H:%M:%S",
    level=logging.DEBUG,
)


def rpc_server(ip, port):
    logging.info("Starting server")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    logging.info(f"Binding server to port {port}")
    server.bind((ip, port))
    server.setblocking(False)
    server.listen(100)
    logging.info(f"Server listening on {ip}:{port}")

    readers = [server]

    while True:
        readable, writable, errored = select.select(readers, [], [], 0.5)

        for s in readable:
            try:
                if s == server:
                    client, address = s.accept()
                    client.setblocking(False)
                    readers.append(client)
                    logging.info(f"Connection at {address}")
                else:
                    data = s.recv(4096).decode("utf-8").strip()
                    if data:
                        logging.info(f"Data: {data}")
                        response = rpc_stub(data)
                        s.send(response)
                    else:
                        logging.info(f"Removing {s}")
                        s.close()
                        readers.remove(s)
            except Exception as exception:
                logging.error(f"{exception.args}")


def main():
    svr = multiprocessing.Process(
        target=rpc_server, args=["localhost", 8000], daemon=True, name="Server"
    )

    while True:
        command = input("Enter a command (start, stop)")
        if command == "start":
            logging.info("Starting the server")
            svr.start()
        if command == "stop":
            logging.info("Stopping the server")
            svr.terminate()
            svr.join()
            svr.close()
            logging.info("Server stopped")

            break
    logging.info("Application finished")


if __name__ == "__main__":
    main()

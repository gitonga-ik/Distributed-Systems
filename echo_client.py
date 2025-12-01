import logging 
import socket

logging.basicConfig(filename="echo_client.log", format='%(levelname)s - %(asctime)s: %(message)s',datefmt='%H:%M:%S', level=logging.DEBUG)

def echo_client(server_ip="localhost", server_port=8000):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        logging.info(f"Connecting to echo server at {server_ip}:{server_port}")
        client.connect((server_ip, server_port))

        while True:
            message = input("Enter your message or 'exit' to exit:")

            if message == "exit":
                client.close()
                exit(0)

            logging.info(f"Message: {message}")
            client.send(message.encode())

            response = client.recv(1024)
            logging.info(f"Response: {response}")
    except ConnectionRefusedError as server_down:
        logging.error(f"Connection refused, {server_down.args}")
        exit(1)

def main():
    echo_client()

if __name__ == "__main__":
    main()
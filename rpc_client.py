import logging
import socket
import json
import uuid

logging.basicConfig(
    filename="rpc_client.log",
    format="%(levelname)s - %(asctime)s: %(message)s",
    datefmt="%H:%M:%S",
    level=logging.DEBUG,
)


def echo_client(server_ip="localhost", server_port=8000):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        logging.info(f"Connecting to rpc server at {server_ip}:{server_port}")
        client.connect((server_ip, server_port))

        while True:
            message = input("Enter your 'continue' to proceed or 'exit' to exit:")

            if message == "exit":
                client.close()
                exit(0)

            request_id = uuid.uuid4()
            options = {"1": "compound interest", "2": "simple interest"}
            function = int(
                input(
                    "Choose function to run:\n1. Compound interest\n2. Simple interest\n:"
                )
            )

            if function == 1:
                principal = float(input("Enter principal amount: "))
                rate = float(input("Enter interest rate: "))
                frequency = float(input("Enter frequency of compounding per year: "))
                time = float(input("Enter time in years: "))

                data = json.dumps(
                    {
                        "function": options[str(function)],
                        "params": [
                            principal,
                            rate,
                            frequency,
                            time,
                        ],
                        "request_id": str(request_id),
                    }
                )
            elif function == 2:
                principal = float(input("Enter principal amount: "))
                rate = float(input("Enter interest rate: "))
                time = float(input("Enter time in years: "))

                data = json.dumps(
                    {
                        "function": options[str(function)],
                        "params": [
                            principal,
                            rate,
                            time,
                        ],
                        "request_id": str(request_id),
                    }
                )

            logging.info(f"Sending request: {request_id}, {data}")
            client.send(data.encode("utf-8"))

            response_data = client.recv(4096).decode("utf-8").strip()
            response = json.loads(response_data)
            logging.info(f"Received response: {response['response_id']}")
            logging.info(
                f"Result: {response['result'] if response['result'] else response['response']}"
            )
    except ConnectionRefusedError as server_down:
        logging.error(f"Connection refused, {server_down.args}")
        exit(1)


def main():
    echo_client()


if __name__ == "__main__":
    main()

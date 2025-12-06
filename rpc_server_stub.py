import json
import uuid
import logging
from procedures import compound_interest, simple_interest

logging.basicConfig(
    filename="rpc_server.log",
    format="%(levelname)s - %(asctime)s: %(message)s",
    datefmt="%H:%M:%S",
    level=logging.DEBUG,
)

FUNCTIONS = {"compound interest": compound_interest, "simple interest": simple_interest}


def rpc_stub(request_data):
    try:
        data = json.loads(request_data)

        function = data["function"]
        parameters = data.get("params", [])
        request_id = data["request_id"]

        if function not in FUNCTIONS:
            raise Exception(f"Function {function} unavailable")

        logging.info(f"Serving request: {request_id} for a {function} calculation")

        results = FUNCTIONS[function](*parameters)
        response_id = uuid.uuid4()

        response = {"result": results, "response_id": str(response_id)}
        logging.info(f"Response generated: {response_id}, {response}")

        return json.dumps(response).encode("utf-8")
    except Exception as e:
        logging.error(f"Unable to process request:{request_id},{e.args}")

        response_id = uuid.uuid4()
        response = {
            "response": f"Unable to process request:{request_id}",
            "response_id": str(response_id),
        }
        logging.info(f"Response generated: {response_id}, response")

        return json.dumps(response).encode("utf-8")


if __name__ == "__main__":
    request_id = uuid.uuid4()
    data = json.dumps(
        {
            "function": "compound interest",
            "params": [100000, 3.875, 12, 7.5],
            "request_id": str(request_id),
        }
    )
    print(rpc_stub(data))

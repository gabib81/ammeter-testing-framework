import socket
from typing import Optional


class AmmeterClientError(Exception):
    """
    Custom exception for ammeter client communication errors.
    """
    pass


def request_current_from_ammeter(
    port: int,
    command: bytes,
    host: str = "localhost",
    timeout: float = 5.0,
    print_result: bool = True
) -> Optional[float]:
    """
    Sends a measurement command to an ammeter emulator and returns the current value as a float.

    Args:
        port: The TCP port of the ammeter emulator.
        command: The command to send to the ammeter emulator.
        host: The host where the emulator is running.
        timeout: Socket timeout in seconds.
        print_result: Whether to print the measurement result to the console.

    Returns:
        The current measurement as a float if the request succeeds.
        None if the request fails.

    Notes:
        The function keeps backward compatibility with the original behavior by printing
        the received measurement, but it also returns the numeric value for further processing.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(timeout)
            client_socket.connect((host, port))
            client_socket.sendall(command)

            data = client_socket.recv(1024)

            if not data:
                raise AmmeterClientError(
                    f"No data received from ammeter on port {port}"
                )

            decoded_data = data.decode("utf-8").strip()
            current_value = float(decoded_data)

            if print_result:
                print(
                    f"Received current measurement from port {port}: "
                    f"{current_value} A"
                )

            return current_value

    except socket.timeout:
        print(f"Timeout while requesting measurement from port {port}")
        return None

    except ConnectionRefusedError:
        print(f"Connection refused while connecting to port {port}")
        return None

    except ValueError:
        print(
            f"Invalid numeric response received from port {port}: "
            f"{data.decode('utf-8', errors='replace') if 'data' in locals() else 'N/A'}"
        )
        return None

    except OSError as error:
        print(f"Socket error while communicating with port {port}: {error}")
        return None

    except AmmeterClientError as error:
        print(str(error))
        return None
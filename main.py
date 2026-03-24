import socket
import threading

def send_logs(client_id):
    try:
        with socket.create_connection(("127.0.0.1", 4000)) as sock:
            for i in range(1000):
                msg = f"Client-{client_id} | Log sequence {i}\n"
                sock.sendall(msg.encode())
    except Exception as e:
        print(f"Error in client {client_id}: {e}")


def main():
    print("Hello from logger-generator-python!")
    # Simulate 50 concurrent logging agents
    threads = []
    for i in range(50):
        t = threading.Thread(target=send_logs, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    



if __name__ == "__main__":
    main()

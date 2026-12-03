# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #   1. Define an async helper that returns n * 2.
    #   2. Build one coroutine per number.
    #   3. Run them all at once with asyncio.gather, which keeps input order.
    #   4. Return that list of doubled values.
    async def double(n):
        return n * 2

    return list(await asyncio.gather(*(double(n) for n in numbers)))


async def fastest(jobs):
    # Outline:
    #   1. Define an async helper that sleeps for `delay`, then returns `label`.
    #   2. Start one coroutine per (label, delay) pair.
    #   3. Use asyncio.as_completed so results arrive in finish order.
    #   4. Return the label from the first one that finishes.
    async def run(label, delay):
        await asyncio.sleep(delay)
        return label

    for finished in asyncio.as_completed(run(label, delay) for label, delay in jobs):
        return await finished


def echo_once(host, port, message):
    # Outline:
    #   1. Open a TCP socket and connect to (host, port).
    #   2. Encode the message to bytes and send it all.
    #   3. Receive the reply, decode it to a string, and return it.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode())
        return sock.recv(1024).decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()

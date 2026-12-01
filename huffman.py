"""Build Huffman codes and calculate the encoded payload length."""

from heapq import heappop, heappush
from itertools import count

FREQUENCIES = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}


def huffman_codes(frequencies):
    tickets = count()
    heap = []
    merges = []
    for symbol, frequency in frequencies.items():
        heappush(heap, (frequency, next(tickets), symbol))

    while len(heap) > 1:
        left_weight, _, left = heappop(heap)
        right_weight, _, right = heappop(heap)
        weight = left_weight + right_weight
        merges.append((left, left_weight, right, right_weight, weight))
        heappush(heap, (weight, next(tickets), (left, right)))

    codes = {}

    def assign(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix or "0"
            return
        left, right = node
        assign(left, prefix + "0")
        assign(right, prefix + "1")

    if heap:
        assign(heap[0][2], "")
    return codes, merges


def encode(message, codes):
    return "".join(codes[symbol] for symbol in message)


def main():
    codes, _ = huffman_codes(FREQUENCIES)
    length = 0
    for symbol, frequency in FREQUENCIES.items():
        bits = frequency * len(codes[symbol])
        print(f"{symbol}: {codes[symbol]} ({bits} bits total)")
        length += bits
    # Frequencies specify counts. Use grouped symbols as a sample message.
    sample = "".join(symbol * f for symbol, f in FREQUENCIES.items())
    print("Sample encoded string:", encode(sample, codes))
    print(f"Encoded length: {length} bits")


if __name__ == "__main__":
    main()

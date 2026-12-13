import heapq
from collections import Counter


class HuffmanNode:
    def __init__(self, char, freq, left=None, right=None):
        
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        if self.freq == other.freq:
            return True
        return self.freq < other.freq


def build_huffman_tree(text: str):
    if not text:
        return None

    freq_map = Counter(text)
    heap = []

    for char, freq in freq_map.items():
        heapq.heappush(heap, HuffmanNode(char, freq))

    if len(heap) == 1:
        only_node = heapq.heappop(heap)
        return HuffmanNode(None, only_node.freq, left=only_node, right=None)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(None, left.freq + right.freq, left=left, right=right)
        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(node, current_code="", codes=None):
    if codes is None:
        codes = {}

    if node is not None:
        if node.char is not None:
            codes[node.char] = current_code
        generate_codes(node.left, current_code + "0", codes)
        generate_codes(node.right, current_code + "1", codes)

    return codes


def huffman_encode(text: str, codes: dict) -> str:
    return "".join(codes[ch] for ch in text)


def huffman_decode(encoded_bits: str, root: HuffmanNode) -> str:
    if not root or not encoded_bits:
        return ""

    decoded = []
    current = root

    for bit in encoded_bits:
        if bit == "0":
            current = current.left
        elif bit == "1":
            current = current.right
        else:
            raise ValueError("Invalid bit in encoded string")

        if current.char is not None:
            decoded.append(current.char)
            current = root

    return "".join(decoded)


if __name__ == "__main__":
    sample_text = input("Enter text to encode with Huffman coding: ")

    root = build_huffman_tree(sample_text)
    huffman_codes = generate_codes(root)
    encoded_data = huffman_encode(sample_text, huffman_codes)
    decoded_data = huffman_decode(encoded_data, root)

    print("\nCharacter Frequencies:", dict(Counter(sample_text)))
    print("Huffman Codes:")
    for ch, code in sorted(huffman_codes.items(), key=lambda x: (len(x[1]), x[0])):
        display_ch = "\n" if ch == "\n" else ("SPACE" if ch == " " else ch)
        print(f"'{display_ch}': {code}")

    print("\nEncoded Bitstream :", encoded_data)
    print("Decoded Text      :", decoded_data)
    print("Matches Original  :", decoded_data == sample_text)
    print("Original Bits (8b):", len(sample_text) * 8)
    print("Compressed Bits   :", len(encoded_data))
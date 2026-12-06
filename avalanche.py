import hashlib
import statistics

def hamming_distance(a, b) -> int:
    distance = 0
    for i in range(0, len(a)):
        if a[i] != b[i]:
            distance += 1
            
    return distance

def dists_from_file(filename: str) -> list[int]:
    dists = []
    
    with open(filename) as f:
        # Making iterable so looping is easier
        lines = iter(f.readlines())
        for line1, line2 in zip(lines, lines):
            # Stripping whitespace from lines
            line1 = line1.strip()
            line2 = line2.strip()
            
            # Encoding the string
            line1_bytes = line1.encode('utf-8')
            line2_bytes = line2.encode('utf-8')
            
            # Computing hash for each
            hash1 = hashlib.sha256(line1_bytes).digest()
            hash2 = hashlib.sha256(line2_bytes).digest()
            
            # Convert to integer, then format as bit string
            hash1_bits = f"{int.from_bytes(hash1, 'big'):0256b}"
            hash2_bits = f"{int.from_bytes(hash2, 'big'):0256b}"
            
            # Calculate hamming distance
            dist = hamming_distance(hash1_bits, hash2_bits)
            dists.append(dist)
    
    return dists
            


if __name__ == "__main__":
    
    filename = "SHA_text_files/sha256_random_pairs.txt"
    
    dists = dists_from_file(filename)
    
    minimum = min(dists)
    maximum = max(dists)
    mean = statistics.mean(dists)
    stdev = statistics.stdev(dists)
    
    print(f"Minimum distance: {minimum}\n"
          f"Maximum distance: {maximum}\n"
          f"Mean of Hamming distances: {mean:.3f}\n"
          f"Standard deviation of Hamming distances: {stdev:.3f}")
    
    """
    Flipping only one character in the input strings results in ~126 bit difference in the output hash, with a
    minimum difference of 109 (using the sample pairs). This is strong evidence for the avalanche effect, as
    small changes to the input string result in large changes to the hash output.
    """
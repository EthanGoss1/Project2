"""
Instructions:

Using the entire SHA-256 output will likely result in no collisions (though you're welcome to check!) (heck nah).  
Instead, create a truncated hash which takes the first n bits of the SHA-256, for different values of n.  Write a program that:

    Computes the SHA-256 hash for each string
    Keeps only the first n bits      (truncated_hash)
    Compares the truncated hash to previously computed hashes
    Stops when a collision is found (find_collision)
    Reports the number of inputs required for a collision to be found (in the main section)

Run your program for various numbers of n.  Note: If you try this with n > 20, it becomes difficult to find collisions.
"""

import hashlib
import math
import random
import string


def truncated_hash(s, n):
    # Calculate the SHA-256 hash, then only keep first n
    digest = hashlib.sha256(s.encode()).digest()
    return int.from_bytes(digest, "big") >> (256 - n)


def find_collision(strings, n):
    seen = {}  # truncated hash -> string that produced it
    count = 0
    for s in strings:
        count += 1
        h = truncated_hash(s, n)
        if h in seen and seen[h] != s:
            return count, seen[h], s
        seen[h] = s
    return None  # ran out of strings to see


def random_string(length=20):
    # Build a random string of letters and digits
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def random_strings():
    # Generate a ton of em
    while True:
        yield random_string()


if __name__ == "__main__":
    # Read in the strings from the files and find collisions for various n
    files = ["SHA_text_files/random_strings.txt", "SHA_text_files/random_strings_500.txt", 
    "SHA_text_files/random_strings_1000.txt"]

    for filename in files:
        with open(filename) as f:
            strings = [line.strip() for line in f if line.strip()]

        print(f"{filename} ({len(strings)} strings)")
        for n in range(4, 22, 2): # Even values of n from 4 to 20
            result = find_collision(strings, n)
            if result is None:
                print(f"  n = {n:2}: no collision found")
            else:
                count, a, b = result
                print(f"  n = {n:2}: collision after {count} inputs ({a}, {b})")
        print()


    # Repeat with random strings and average to compare against the birthday prediction
    random.seed(68419) #my lawyers have advised me to not choose my first choice of number
    trials = 100

    print(f"Random strings, average of {trials} trials")
    for n in range(4, 25, 2):
        total = 0
        for i in range(trials):
            total += find_collision(random_strings(), n)[0]
        average = total / trials
        prediction = math.sqrt(math.pi / 2 * 2 ** n)
        print(f"  n = {n:2}: average {average:.1f} inputs, predicted {prediction:.1f}")

"""
The birthday bound predicts a collision after about sqrt(pi/2 * 2^n), roughly 1.25 * 2^(n/2)
inputs. The random-string averages matched this fairly closely: from n = 4 to n = 22 they were
within about 10% of the prediction (for example, for n = 16, 328 measured vs 321 predicted), and
the count roughly doubled every time n went up by 2 (which matches 2^(n/2) growth).
Small n ran slightly high because the formula is only close to exact for large n. The n = 24 
average (4606 vs 5134) was low, likely because of random variation over only 100 trials.
"""
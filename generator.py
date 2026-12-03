#!/usr/bin/env python3
"""Generate secure random passwords using the secrets module."""
import argparse
import secrets
import string

SYMBOLS = "!@$%^*-_"
MIN_LENGTH = 4


def generate(length=16, symbols=True):
    if length < MIN_LENGTH:
        raise ValueError(f"length must be at least {MIN_LENGTH}")
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if symbols:
        pools.append(SYMBOLS)
    chars = "".join(pools)
    # guarantee at least one character from every pool
    password = [secrets.choice(pool) for pool in pools]
    password += [secrets.choice(chars) for _ in range(length - len(password))]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Secure password generator.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passwords to print")
    parser.add_argument("--no-symbols", action="store_true", help="use letters and digits only")
    args = parser.parse_args(argv)
    for _ in range(args.count):
        print(generate(args.length, not args.no_symbols))


if __name__ == "__main__":
    main()

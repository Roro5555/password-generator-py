# Password Generator

A secure random password generator written in Python. It uses the `secrets` module and always includes lowercase letters, uppercase letters, digits and (optionally) symbols. No dependencies, just Python 3.8 or newer.

## Usage

```bash
python generator.py                  # one 16-character password
python generator.py -l 24            # choose the length
python generator.py -n 5             # print five passwords
python generator.py --no-symbols     # letters and digits only
```

## Use it from Python

```python
from generator import generate

print(generate(20))
```

## Run the tests

```bash
python -m unittest -v
```

## License

MIT, see [LICENSE](LICENSE).

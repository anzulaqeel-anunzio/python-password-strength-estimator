# Password Strength Estimator

A tool that calculates the entropy (information density) of a password to estimate its resistance to brute-force attacks.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Entropy Calculation**: Uses `L * log2(N)` formula.
*   **Charset Analysis**: Detects lowercase, uppercase, digits, and special characters.
*   **Secure Input**: Uses `getpass` to hide input in the terminal.

## Usage

```bash
python run_estimator.py
```

### Examples

**1. Interactive Mode**
```bash
python run_estimator.py
Enter password to check: *******
# Output: Strong (72 bits)
```

**2. Argument Mode (Not recommended for real passwords)**
```bash
python run_estimator.py "correct-horse-battery-staple"
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.

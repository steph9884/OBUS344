# Secure Query Parameter Generator

A Python script that generates secure query parameters for website authentication and security purposes. This tool creates randomized parameters like `fromPWA=1&pwd=abc123&_x_zm_rtaid=random123&_x_zm_rhtaid=456` to help secure your web applications.

## Features

- 🔒 **Cryptographically secure** random generation using Python's `secrets` module
- 🎛️ **Highly customizable** parameter lengths and formats
- 🌐 **URL encoding** support for safe web usage
- 📊 **Multiple parameter sets** generation
- 🔧 **Custom parameters** support
- 💻 **Command-line interface** with extensive options

## Installation

No external dependencies required! The script uses only Python standard library modules.

```bash
# Make the script executable
chmod +x generate_query_params.py

# Run directly
./generate_query_params.py
```

## Usage

### Basic Usage

Generate default parameters:
```bash
python3 generate_query_params.py
```

Output:
```
🔒 Secure Query Parameter Generator
========================================

Generated Parameters:
  fromPWA: 1
  pwd: mS4sBP
  _x_zm_rtaid: randomkJE
  _x_zm_rhtaid: 123

Query String:
  fromPWA=1&pwd=mS4sBP&_x_zm_rtaid=randomkJE&_x_zm_rhtaid=123
```

### Advanced Options

```bash
# Generate with custom password length and symbols
python3 generate_query_params.py --pwd-length 12 --pwd-symbols

# Generate multiple parameter sets
python3 generate_query_params.py --count 5

# Generate with custom prefix and lengths
python3 generate_query_params.py --rtaid-prefix "token" --rhtaid-length 6

# Generate with base URL
python3 generate_query_params.py --base-url "https://mysite.com/secure"

# Add custom parameters
python3 generate_query_params.py --custom-param "session" "abc123" --custom-param "user_id" "456"
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--pwd-length` | Length of the password | 6 |
| `--pwd-symbols` | Include symbols in password | False |
| `--rtaid-length` | Total length of rtaid token | 9 |
| `--rtaid-prefix` | Prefix for rtaid token | "random" |
| `--rhtaid-length` | Length of rhtaid numeric ID | 3 |
| `--no-pwa` | Exclude fromPWA parameter | False |
| `--base-url` | Base URL to append parameters to | None |
| `--count` | Number of parameter sets to generate | 1 |
| `--custom-param` | Add custom parameter (key value) | None |

## Parameter Explanations

- **fromPWA**: Indicates if the request comes from a Progressive Web App
- **pwd**: Secure password/token for authentication
- **_x_zm_rtaid**: Real-time analytics ID with customizable prefix
- **_x_zm_rhtaid**: Real-time host analytics ID (numeric)

## Security Features

- Uses `secrets` module for cryptographically strong random generation
- Supports alphanumeric and symbol character sets
- Proper URL encoding for web safety
- No predictable patterns in generated tokens

## Examples

### Generate secure tokens for API authentication:
```bash
python3 generate_query_params.py --pwd-length 16 --pwd-symbols --rtaid-prefix "api"
```

### Generate multiple parameter sets for testing:
```bash
python3 generate_query_params.py --count 10 --base-url "https://api.example.com/v1/secure"
```

### Generate with custom tracking parameters:
```bash
python3 generate_query_params.py --custom-param "campaign" "summer2024" --custom-param "source" "email"
```

## Use Cases

- 🔐 **API Authentication**: Generate secure tokens for API access
- 📊 **Analytics Tracking**: Create unique identifiers for user tracking
- 🌐 **Web Security**: Add randomized parameters to prevent unauthorized access
- 🧪 **Testing**: Generate multiple parameter sets for testing scenarios
- 🔗 **URL Security**: Create secure URLs with embedded authentication

## Security Best Practices

1. **Regenerate regularly**: Don't reuse the same parameters for extended periods
2. **Server-side validation**: Always validate parameters on your server
3. **HTTPS only**: Use these parameters only over secure connections
4. **Log monitoring**: Monitor usage patterns for suspicious activity
5. **Expiration**: Implement time-based expiration for generated tokens

## License

This script is provided as-is for educational and practical use. Feel free to modify and adapt it to your specific security requirements.
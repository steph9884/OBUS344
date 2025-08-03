# 🔒 URL Obfuscator - Secure URL Protection Tool

A comprehensive URL obfuscation tool designed to enhance website security by making URLs harder to predict, enumerate, or reverse-engineer. Perfect for protecting sensitive endpoints, admin panels, and API routes.

## 🚀 Features

### Obfuscation Methods
- **Base64 Encoding**: Simple and effective URL-safe base64 encoding
- **Hexadecimal Encoding**: Convert URLs to hexadecimal representation
- **Custom Character Mapping**: Unique character substitution per session
- **Time-based Obfuscation**: Secure tokens with HMAC signatures and expiration
- **Multi-layer Protection**: Combine multiple methods for maximum security

### Additional Security Features
- **Decoy URL Generation**: Create fake URLs to confuse attackers
- **HMAC Signature Validation**: Cryptographic verification for time-based tokens
- **Expiration Times**: Automatic token invalidation
- **Session-unique Mappings**: Different obfuscation patterns per session

### Interface Options
- **Command Line Interface**: Full-featured CLI tool
- **Web Interface**: User-friendly web application
- **Python Library**: Import and use in your own projects

## 📦 Installation

1. Clone or download the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🖥️ Web Interface

Start the web server:
```bash
python web_interface.py
```

Then open your browser to `http://localhost:5000`

The web interface provides:
- ✨ Modern, responsive design
- 🎯 Three main tabs: Obfuscate, Deobfuscate, Generate Decoys
- 📋 One-click copy functionality
- ⚡ Real-time processing
- 📱 Mobile-friendly interface

## 💻 Command Line Usage

### Basic Examples

**Obfuscate a URL with Base64:**
```bash
python url_obfuscator.py "https://webmail-auth098.peninsullauniversesa.it.com"
# Output: Base64 obfuscated: aHR0cHM6Ly93ZWJtYWlsLWF1dGgwOTgucGVuaW5zdWxsYXVuaXZlcnNlc2EuaXQuY29t
```

**Obfuscate with different methods:**
```bash
# Hexadecimal
python url_obfuscator.py -m hex "https://example.com/admin"

# Custom mapping
python url_obfuscator.py -m custom "https://example.com/admin"

# Time-based (expires in 30 minutes)
python url_obfuscator.py -m time -t 30 "https://example.com/admin"

# Multi-layer (maximum security)
python url_obfuscator.py -m multi "https://example.com/admin"
```

**Deobfuscate URLs:**
```bash
# Base64
python url_obfuscator.py -d -m base64 "aHR0cHM6Ly9leGFtcGxlLmNvbS9hZG1pbg"

# Time-based (requires secret key)
python url_obfuscator.py -d -m time -k "your-secret-key" "obfuscated-token"
```

**Generate decoy URLs:**
```bash
python url_obfuscator.py --decoys 15 "webmail-auth098.peninsullauniversesa.it.com"
```

### Advanced Options

```bash
# Custom multi-layer sequence
python url_obfuscator.py -m multi --layers hex base64 "https://example.com"

# Time-based with custom validity
python url_obfuscator.py -m time -t 120 -k "my-secret-key" "https://example.com"
```

## 🔐 Security Considerations

### Time-based Obfuscation
- Uses HMAC-SHA256 for cryptographic integrity
- Includes timestamp and expiration validation
- Requires secret key for deobfuscation
- Prevents replay attacks with time expiration

### Custom Mapping
- Generates unique character substitution per session
- Makes pattern recognition difficult
- Randomized mapping for each obfuscator instance

### Best Practices
1. **Use time-based obfuscation** for highly sensitive URLs
2. **Store secret keys securely** and rotate them regularly
3. **Combine with HTTPS** for transport layer security
4. **Use decoy URLs** to create noise and confusion
5. **Monitor access patterns** for suspicious activity
6. **Set appropriate expiration times** based on use case

## 🎯 Use Cases

### 1. Admin Panel Protection
```python
from url_obfuscator import URLObfuscator

obfuscator = URLObfuscator()
admin_url = "https://mysite.com/admin"
obfuscated, token = obfuscator.time_based_obfuscate(admin_url, 60)
print(f"Protected admin URL: {obfuscated}")
```

### 2. API Endpoint Obfuscation
```python
# Obfuscate API endpoints to prevent enumeration
api_url = "https://api.example.com/v1/users/sensitive-data"
obfuscated = obfuscator.multi_layer_obfuscate(api_url)
```

### 3. Temporary Access Links
```python
# Create time-limited access URLs
download_url = "https://files.example.com/secret-document.pdf"
temp_url, token = obfuscator.time_based_obfuscate(download_url, 30)  # 30 minutes
```

### 4. Decoy Generation for Honeypots
```python
# Generate decoy URLs for security monitoring
real_url = "webmail-auth098.company.com"
decoys = obfuscator.generate_decoy_urls(real_url, 20)
# Deploy decoys as honeypots to detect scanning attempts
```

## 🏗️ Architecture

### URLObfuscator Class Methods

| Method | Description | Security Level |
|--------|-------------|----------------|
| `base64_obfuscate()` | URL-safe base64 encoding | Low |
| `hex_obfuscate()` | Hexadecimal encoding | Low-Medium |
| `custom_map_obfuscate()` | Character substitution | Medium |
| `time_based_obfuscate()` | HMAC + expiration | High |
| `multi_layer_obfuscate()` | Combined methods | Very High |
| `generate_decoy_urls()` | Pattern-based decoys | N/A (Utility) |

### Security Features

- **HMAC Verification**: Prevents token tampering
- **Time Validation**: Automatic expiration
- **Random Mapping**: Session-unique obfuscation
- **Layered Encoding**: Multiple obfuscation layers
- **Decoy Generation**: Confusion and misdirection

## 🛡️ Example: Securing Your Website

Let's say you have a sensitive webmail interface at:
`https://webmail-auth098.peninsullauniversesa.it.com`

### Step 1: Generate Obfuscated URL
```bash
python url_obfuscator.py -m time -t 240 "https://webmail-auth098.peninsullauniversesa.it.com"
```

### Step 2: Create Decoy URLs
```bash
python url_obfuscator.py --decoys 20 "webmail-auth098.peninsullauniversesa.it.com"
```

### Step 3: Deploy Security Monitoring
- Set up the decoy URLs as honeypots
- Monitor access to detect scanning attempts
- Use the obfuscated URL for legitimate access
- Rotate tokens regularly

## 🔧 Configuration

### Environment Variables
```bash
export URL_OBFUSCATOR_SECRET="your-secret-key"
export URL_OBFUSCATOR_DEFAULT_EXPIRY="60"
```

### Custom Configuration
```python
# Initialize with custom settings
obfuscator = URLObfuscator(secret_key="your-custom-key")

# Configure default layers for multi-layer obfuscation
custom_layers = ['custom_map', 'hex', 'base64']
obfuscated = obfuscator.multi_layer_obfuscate(url, custom_layers)
```

## 🚨 Limitations and Warnings

1. **Not a replacement for proper authentication** - Always implement proper access controls
2. **URL length increase** - Obfuscated URLs are longer than originals
3. **Performance overhead** - Multi-layer obfuscation has computational cost
4. **Key management** - Secret keys must be stored securely
5. **Time synchronization** - Time-based tokens require synchronized clocks

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

This project is provided as-is for educational and security research purposes.

## ⚠️ Disclaimer

This tool is designed for legitimate security purposes. Users are responsible for complying with applicable laws and regulations. The authors are not responsible for misuse of this software.

---

**Example with your URL:**
```bash
# Obfuscate your webmail URL
python url_obfuscator.py -m time -t 60 "https://webmail-auth098.peninsullauniversesa.it.com"

# Generate decoys to confuse attackers
python url_obfuscator.py --decoys 10 "webmail-auth098.peninsullauniversesa.it.com"
```

This will create a secure, time-limited obfuscated URL along with decoy URLs to enhance your website's security posture.
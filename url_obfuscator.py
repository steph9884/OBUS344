#!/usr/bin/env python3
"""
URL Obfuscator - A secure URL obfuscation tool
Provides multiple methods to obfuscate URLs to enhance security and prevent enumeration attacks.
"""

import base64
import hashlib
import hmac
import json
import random
import string
import time
import urllib.parse
from typing import Dict, List, Optional, Tuple
import argparse


class URLObfuscator:
    def __init__(self, secret_key: str = None):
        """Initialize the URL obfuscator with a secret key for HMAC operations."""
        self.secret_key = secret_key or self._generate_secret_key()
        self.custom_alphabet = self._generate_custom_alphabet()
        self.reverse_alphabet = {v: k for k, v in self.custom_alphabet.items()}
    
    def _generate_secret_key(self) -> str:
        """Generate a random secret key."""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    def _generate_custom_alphabet(self) -> Dict[str, str]:
        """Generate a custom character mapping for obfuscation."""
        normal = string.ascii_letters + string.digits + '-._~'
        shuffled = list(normal)
        random.shuffle(shuffled)
        return dict(zip(normal, shuffled))
    
    def base64_obfuscate(self, url: str) -> str:
        """Obfuscate URL using base64 encoding with URL-safe characters."""
        encoded = base64.urlsafe_b64encode(url.encode()).decode()
        # Remove padding to make it less obvious it's base64
        return encoded.rstrip('=')
    
    def base64_deobfuscate(self, obfuscated: str) -> str:
        """Deobfuscate base64 encoded URL."""
        # Add back padding
        missing_padding = len(obfuscated) % 4
        if missing_padding:
            obfuscated += '=' * (4 - missing_padding)
        return base64.urlsafe_b64decode(obfuscated.encode()).decode()
    
    def hex_obfuscate(self, url: str) -> str:
        """Obfuscate URL using hexadecimal encoding."""
        return url.encode().hex()
    
    def hex_deobfuscate(self, obfuscated: str) -> str:
        """Deobfuscate hexadecimal encoded URL."""
        return bytes.fromhex(obfuscated).decode()
    
    def custom_map_obfuscate(self, url: str) -> str:
        """Obfuscate URL using custom character mapping."""
        return ''.join(self.custom_alphabet.get(c, c) for c in url)
    
    def custom_map_deobfuscate(self, obfuscated: str) -> str:
        """Deobfuscate custom mapped URL."""
        return ''.join(self.reverse_alphabet.get(c, c) for c in obfuscated)
    
    def time_based_obfuscate(self, url: str, validity_minutes: int = 60) -> Tuple[str, str]:
        """
        Create a time-based obfuscated URL with expiration.
        Returns (obfuscated_url, token) where token must be provided for deobfuscation.
        """
        timestamp = int(time.time())
        expiry = timestamp + (validity_minutes * 60)
        
        # Create payload with URL and expiry
        payload = {
            'url': url,
            'exp': expiry,
            'ts': timestamp
        }
        
        payload_json = json.dumps(payload, separators=(',', ':'))
        encoded_payload = base64.urlsafe_b64encode(payload_json.encode()).decode().rstrip('=')
        
        # Create HMAC signature
        signature = hmac.new(
            self.secret_key.encode(),
            encoded_payload.encode(),
            hashlib.sha256
        ).hexdigest()[:16]  # Truncate for shorter URLs
        
        token = f"{encoded_payload}.{signature}"
        
        # Further obfuscate the token
        obfuscated_token = self.base64_obfuscate(token)
        
        return obfuscated_token, token
    
    def time_based_deobfuscate(self, obfuscated_token: str) -> Optional[str]:
        """
        Deobfuscate a time-based URL and validate expiration.
        Returns the original URL if valid, None if expired or invalid.
        """
        try:
            # First deobfuscate the token
            token = self.base64_deobfuscate(obfuscated_token)
            
            # Split token into payload and signature
            if '.' not in token:
                return None
            
            encoded_payload, signature = token.rsplit('.', 1)
            
            # Verify signature
            expected_signature = hmac.new(
                self.secret_key.encode(),
                encoded_payload.encode(),
                hashlib.sha256
            ).hexdigest()[:16]
            
            if not hmac.compare_digest(signature, expected_signature):
                return None
            
            # Decode payload
            missing_padding = len(encoded_payload) % 4
            if missing_padding:
                encoded_payload += '=' * (4 - missing_padding)
            
            payload_json = base64.urlsafe_b64decode(encoded_payload.encode()).decode()
            payload = json.loads(payload_json)
            
            # Check expiration
            current_time = int(time.time())
            if current_time > payload['exp']:
                return None
            
            return payload['url']
            
        except Exception:
            return None
    
    def multi_layer_obfuscate(self, url: str, layers: List[str] = None) -> str:
        """
        Apply multiple obfuscation layers in sequence.
        Default layers: ['custom_map', 'hex', 'base64']
        """
        if layers is None:
            layers = ['custom_map', 'hex', 'base64']
        
        result = url
        for layer in layers:
            if layer == 'base64':
                result = self.base64_obfuscate(result)
            elif layer == 'hex':
                result = self.hex_obfuscate(result)
            elif layer == 'custom_map':
                result = self.custom_map_obfuscate(result)
        
        return result
    
    def multi_layer_deobfuscate(self, obfuscated: str, layers: List[str] = None) -> str:
        """
        Remove multiple obfuscation layers in reverse sequence.
        Default layers: ['base64', 'hex', 'custom_map'] (reverse of obfuscation)
        """
        if layers is None:
            layers = ['base64', 'hex', 'custom_map']
        
        result = obfuscated
        for layer in layers:
            if layer == 'base64':
                result = self.base64_deobfuscate(result)
            elif layer == 'hex':
                result = self.hex_deobfuscate(result)
            elif layer == 'custom_map':
                result = self.custom_map_deobfuscate(result)
        
        return result
    
    def generate_decoy_urls(self, base_pattern: str, count: int = 10) -> List[str]:
        """
        Generate decoy URLs that follow a similar pattern to confuse attackers.
        Example: webmail-auth098.peninsullauniversesa.it.com -> multiple variations
        """
        decoys = []
        
        # Parse the pattern
        parts = base_pattern.split('.')
        if len(parts) < 2:
            return decoys
        
        # Extract components
        subdomain_parts = parts[0].split('-')
        domain_parts = parts[1:]
        
        for _ in range(count):
            # Vary the numeric part
            new_subdomain_parts = subdomain_parts.copy()
            for i, part in enumerate(new_subdomain_parts):
                if any(c.isdigit() for c in part):
                    # Replace digits with random ones
                    new_part = ''.join(
                        str(random.randint(0, 9)) if c.isdigit() else c 
                        for c in part
                    )
                    new_subdomain_parts[i] = new_part
            
            # Occasionally add random suffixes
            if random.random() < 0.3:
                new_subdomain_parts.append(f"{random.choice(['srv', 'app', 'api', 'web'])}{random.randint(1, 999):03d}")
            
            new_subdomain = '-'.join(new_subdomain_parts)
            decoy_url = '.'.join([new_subdomain] + domain_parts)
            decoys.append(decoy_url)
        
        return list(set(decoys))  # Remove duplicates


def main():
    parser = argparse.ArgumentParser(description='URL Obfuscator - Secure URL obfuscation tool')
    parser.add_argument('url', help='URL to obfuscate or deobfuscate')
    parser.add_argument('-m', '--method', choices=['base64', 'hex', 'custom', 'time', 'multi'], 
                       default='base64', help='Obfuscation method (default: base64)')
    parser.add_argument('-d', '--decode', action='store_true', help='Decode/deobfuscate the URL')
    parser.add_argument('-t', '--time-minutes', type=int, default=60, 
                       help='Validity time in minutes for time-based obfuscation (default: 60)')
    parser.add_argument('-k', '--key', help='Secret key for time-based obfuscation')
    parser.add_argument('--decoys', type=int, metavar='N', 
                       help='Generate N decoy URLs based on the input pattern')
    parser.add_argument('--layers', nargs='+', choices=['base64', 'hex', 'custom_map'],
                       help='Layers for multi-layer obfuscation (default: custom_map hex base64)')
    
    args = parser.parse_args()
    
    obfuscator = URLObfuscator(secret_key=args.key)
    
    if args.decoys:
        print(f"Generating {args.decoys} decoy URLs based on pattern: {args.url}")
        decoys = obfuscator.generate_decoy_urls(args.url, args.decoys)
        for i, decoy in enumerate(decoys, 1):
            print(f"{i:2d}. {decoy}")
        return
    
    if args.decode:
        # Deobfuscate
        if args.method == 'base64':
            result = obfuscator.base64_deobfuscate(args.url)
        elif args.method == 'hex':
            result = obfuscator.hex_deobfuscate(args.url)
        elif args.method == 'custom':
            result = obfuscator.custom_map_deobfuscate(args.url)
        elif args.method == 'time':
            result = obfuscator.time_based_deobfuscate(args.url)
            if result is None:
                print("ERROR: Token is invalid or expired")
                return
        elif args.method == 'multi':
            result = obfuscator.multi_layer_deobfuscate(args.url, args.layers)
        
        print(f"Original URL: {result}")
    else:
        # Obfuscate
        if args.method == 'base64':
            result = obfuscator.base64_obfuscate(args.url)
            print(f"Base64 obfuscated: {result}")
        elif args.method == 'hex':
            result = obfuscator.hex_obfuscate(args.url)
            print(f"Hex obfuscated: {result}")
        elif args.method == 'custom':
            result = obfuscator.custom_map_obfuscate(args.url)
            print(f"Custom map obfuscated: {result}")
        elif args.method == 'time':
            result, token = obfuscator.time_based_obfuscate(args.url, args.time_minutes)
            print(f"Time-based obfuscated: {result}")
            print(f"Valid for: {args.time_minutes} minutes")
            print(f"Secret key: {obfuscator.secret_key}")
        elif args.method == 'multi':
            result = obfuscator.multi_layer_obfuscate(args.url, args.layers)
            print(f"Multi-layer obfuscated: {result}")
            if args.layers:
                print(f"Layers applied: {' -> '.join(args.layers)}")


if __name__ == "__main__":
    main()
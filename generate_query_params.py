#!/usr/bin/env python3
"""
Secure Query Parameter Generator

This script generates secure query parameters for website authentication
and tracking purposes. It creates parameters like:
fromPWA=1&pwd=abc123&_x_zm_rtaid=random123&_x_zm_rhtaid=456

Usage:
    python generate_query_params.py
    python generate_query_params.py --pwd-length 12 --token-length 16
"""

import argparse
import secrets
import string
import urllib.parse
from typing import Dict, Optional


class QueryParamGenerator:
    """Generator for secure query parameters"""
    
    def __init__(self):
        self.charset_alphanumeric = string.ascii_letters + string.digits
        self.charset_hex = string.hexdigits.lower()
    
    def generate_password(self, length: int = 6, use_symbols: bool = False) -> str:
        """Generate a secure password"""
        charset = self.charset_alphanumeric
        if use_symbols:
            charset += "!@#$%^&*"
        
        return ''.join(secrets.choice(charset) for _ in range(length))
    
    def generate_token(self, length: int = 8, prefix: str = "", use_hex: bool = False) -> str:
        """Generate a secure random token"""
        charset = self.charset_hex if use_hex else self.charset_alphanumeric
        token = ''.join(secrets.choice(charset) for _ in range(length))
        return f"{prefix}{token}" if prefix else token
    
    def generate_numeric_id(self, length: int = 3) -> str:
        """Generate a numeric ID"""
        return ''.join(secrets.choice(string.digits) for _ in range(length))
    
    def generate_params(self, 
                       from_pwa: bool = True,
                       pwd_length: int = 6,
                       pwd_use_symbols: bool = False,
                       rtaid_length: int = 9,
                       rtaid_prefix: str = "random",
                       rhtaid_length: int = 3,
                       custom_params: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        """Generate a complete set of query parameters"""
        
        params = {}
        
        # fromPWA parameter
        if from_pwa:
            params['fromPWA'] = '1'
        
        # Password parameter
        params['pwd'] = self.generate_password(pwd_length, pwd_use_symbols)
        
        # Real-time analytics ID
        rtaid_token = self.generate_token(rtaid_length - len(rtaid_prefix))
        params['_x_zm_rtaid'] = f"{rtaid_prefix}{rtaid_token}"
        
        # Real-time host analytics ID
        params['_x_zm_rhtaid'] = self.generate_numeric_id(rhtaid_length)
        
        # Add any custom parameters
        if custom_params:
            params.update(custom_params)
        
        return params
    
    def format_query_string(self, params: Dict[str, str], url_encode: bool = True) -> str:
        """Format parameters as a query string"""
        if url_encode:
            return urllib.parse.urlencode(params)
        else:
            return '&'.join(f"{key}={value}" for key, value in params.items())
    
    def generate_full_url(self, base_url: str, params: Dict[str, str]) -> str:
        """Generate a complete URL with query parameters"""
        query_string = self.format_query_string(params)
        separator = '&' if '?' in base_url else '?'
        return f"{base_url}{separator}{query_string}"


def main():
    parser = argparse.ArgumentParser(description='Generate secure query parameters')
    parser.add_argument('--pwd-length', type=int, default=6,
                       help='Length of the password (default: 6)')
    parser.add_argument('--pwd-symbols', action='store_true',
                       help='Include symbols in password')
    parser.add_argument('--rtaid-length', type=int, default=9,
                       help='Total length of rtaid token (default: 9)')
    parser.add_argument('--rtaid-prefix', type=str, default='random',
                       help='Prefix for rtaid token (default: random)')
    parser.add_argument('--rhtaid-length', type=int, default=3,
                       help='Length of rhtaid numeric ID (default: 3)')
    parser.add_argument('--no-pwa', action='store_true',
                       help='Exclude fromPWA parameter')
    parser.add_argument('--base-url', type=str,
                       help='Base URL to append parameters to')
    parser.add_argument('--count', type=int, default=1,
                       help='Number of parameter sets to generate (default: 1)')
    parser.add_argument('--custom-param', action='append', nargs=2,
                       metavar=('KEY', 'VALUE'),
                       help='Add custom parameter (can be used multiple times)')
    
    args = parser.parse_args()
    
    # Create custom parameters dict
    custom_params = {}
    if args.custom_param:
        custom_params = dict(args.custom_param)
    
    generator = QueryParamGenerator()
    
    print("🔒 Secure Query Parameter Generator")
    print("=" * 40)
    
    for i in range(args.count):
        if args.count > 1:
            print(f"\nSet {i + 1}:")
        
        # Generate parameters
        params = generator.generate_params(
            from_pwa=not args.no_pwa,
            pwd_length=args.pwd_length,
            pwd_use_symbols=args.pwd_symbols,
            rtaid_length=args.rtaid_length,
            rtaid_prefix=args.rtaid_prefix,
            rhtaid_length=args.rhtaid_length,
            custom_params=custom_params
        )
        
        # Display parameters
        print("\nGenerated Parameters:")
        for key, value in params.items():
            print(f"  {key}: {value}")
        
        # Display query string
        query_string = generator.format_query_string(params)
        print(f"\nQuery String:")
        print(f"  {query_string}")
        
        # Display full URL if base URL provided
        if args.base_url:
            full_url = generator.generate_full_url(args.base_url, params)
            print(f"\nFull URL:")
            print(f"  {full_url}")
        
        print("-" * 40)


if __name__ == "__main__":
    main()
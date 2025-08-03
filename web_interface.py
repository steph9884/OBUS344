#!/usr/bin/env python3
"""
Web Interface for URL Obfuscator
Simple Flask web application for easy URL obfuscation/deobfuscation
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import json
from url_obfuscator import URLObfuscator

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Global obfuscator instance
obfuscator = URLObfuscator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/obfuscate', methods=['POST'])
def obfuscate_url():
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        method = data.get('method', 'base64')
        time_minutes = int(data.get('time_minutes', 60))
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        result = {}
        
        if method == 'base64':
            result['obfuscated'] = obfuscator.base64_obfuscate(url)
            result['method'] = 'Base64'
        elif method == 'hex':
            result['obfuscated'] = obfuscator.hex_obfuscate(url)
            result['method'] = 'Hexadecimal'
        elif method == 'custom':
            result['obfuscated'] = obfuscator.custom_map_obfuscate(url)
            result['method'] = 'Custom Mapping'
        elif method == 'time':
            obfuscated, token = obfuscator.time_based_obfuscate(url, time_minutes)
            result['obfuscated'] = obfuscated
            result['token'] = token
            result['method'] = 'Time-based'
            result['expires_in'] = f"{time_minutes} minutes"
            result['secret_key'] = obfuscator.secret_key
        elif method == 'multi':
            result['obfuscated'] = obfuscator.multi_layer_obfuscate(url)
            result['method'] = 'Multi-layer'
            result['layers'] = 'custom_map → hex → base64'
        
        result['original'] = url
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/deobfuscate', methods=['POST'])
def deobfuscate_url():
    try:
        data = request.get_json()
        obfuscated = data.get('obfuscated', '').strip()
        method = data.get('method', 'base64')
        secret_key = data.get('secret_key', '')
        
        if not obfuscated:
            return jsonify({'error': 'Obfuscated URL is required'}), 400
        
        # Use provided secret key if available
        if secret_key:
            temp_obfuscator = URLObfuscator(secret_key)
        else:
            temp_obfuscator = obfuscator
        
        result = {}
        
        if method == 'base64':
            result['original'] = temp_obfuscator.base64_deobfuscate(obfuscated)
        elif method == 'hex':
            result['original'] = temp_obfuscator.hex_deobfuscate(obfuscated)
        elif method == 'custom':
            result['original'] = temp_obfuscator.custom_map_deobfuscate(obfuscated)
        elif method == 'time':
            original = temp_obfuscator.time_based_deobfuscate(obfuscated)
            if original is None:
                return jsonify({'error': 'Token is invalid or expired'}), 400
            result['original'] = original
        elif method == 'multi':
            result['original'] = temp_obfuscator.multi_layer_deobfuscate(obfuscated)
        
        result['obfuscated'] = obfuscated
        result['method'] = method
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'Deobfuscation failed: {str(e)}'}), 500

@app.route('/decoys', methods=['POST'])
def generate_decoys():
    try:
        data = request.get_json()
        url_pattern = data.get('url_pattern', '').strip()
        count = int(data.get('count', 10))
        
        if not url_pattern:
            return jsonify({'error': 'URL pattern is required'}), 400
        
        if count < 1 or count > 50:
            return jsonify({'error': 'Count must be between 1 and 50'}), 400
        
        decoys = obfuscator.generate_decoy_urls(url_pattern, count)
        
        return jsonify({
            'pattern': url_pattern,
            'decoys': decoys,
            'count': len(decoys)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
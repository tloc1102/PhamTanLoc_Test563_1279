from flask import Flask, request, jsonify
from transposition import TranspositionCipher

app = Flask(__name__)

# Khởi tạo đối tượng thuật toán
transposition_cipher = TranspositionCipher()

# --- Route cho Transposition Cipher ---

@app.route('/api/transposition/encrypt', methods=['POST'])
def transposition_encrypt():
    data = request.get_json()
    if not data or 'plain_text' not in data or 'key' not in data:
        return jsonify({'error': 'Thiếu dữ liệu plain_text hoặc key'}), 400
    
    plain_text = data.get('plain_text')
    try:
        key = int(data.get('key'))
    except ValueError:
        return jsonify({'error': 'Key phải là một số nguyên'}), 400
        
    encrypted_text = transposition_cipher.encrypt(plain_text, key)
    return jsonify({'encrypted_text': encrypted_text})

@app.route('/api/transposition/decrypt', methods=['POST'])
def transposition_decrypt():
    data = request.get_json()
    if not data or 'cipher_text' not in data or 'key' not in data:
        return jsonify({'error': 'Thiếu dữ liệu cipher_text hoặc key'}), 400
        
    cipher_text = data.get('cipher_text')
    try:
        key = int(data.get('key'))
    except ValueError:
        return jsonify({'error': 'Key phải là một số nguyên'}), 400
        
    decrypted_text = transposition_cipher.decrypt(cipher_text, key)
    return jsonify({'decrypted_text': decrypted_text})

# --- Hàm main để chạy Server ---

if __name__ == '__main__':
    # Chạy ứng dụng ở port 5000 (mặc định)
    app.run(debug=True)
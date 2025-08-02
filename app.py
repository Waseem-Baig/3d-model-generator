from flask import Flask, render_template, request, jsonify
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

app = Flask(__name__)

# Load model and tokenizer
tokenizer = AutoTokenizer.from_pretrained("Zhengyi/LLaMA-Mesh")
model = AutoModelForCausalLM.from_pretrained("Zhengyi/LLaMA-Mesh")

@app.route('/')
def index():
    return render_template('index. ')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        input_text = request.form['input_text']
        max_length = int(request.form.get('max_length', 100))
        
        # Tokenize input
        inputs = tokenizer(input_text, return_tensors="pt")
        
        # Generate output
        with torch.no_grad():
            outputs = model.generate(
                inputs.input_ids,
                max_length=max_length,
                num_return_sequences=1,
                temperature=0.7,
                top_p=0.9
            )
        
        # Decode output
        generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        return jsonify({
            'success': True,
            'generated_text': generated_text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, jsonify
from lxml import etree as ET
import json

app = Flask(__name__)
XML_FILE = 'images.xml'
parser = ET.XMLParser(load_dtd=True, resolve_entities=True)
app.config['MAX_CONTENT_LENGTH'] = 1 * 1024 * 1024 

# Load images once on startup
def load_images_from_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    images = {}
    for img in root.findall('image'):
        img_id = img.find('id').text
        images[img_id] = {
            'id': img_id,
            'filename': img.find('filename').text,
            'title': img.find('title').text,
            'caption': img.find('caption').text,
        }
    return images

IMAGES = load_images_from_xml(XML_FILE)
MAX_ID = max(int(i) for i in IMAGES.keys())  # Maximum ID for client-side random generation

@app.route('/')
def index():
    return render_template('gallery.html', max_id=MAX_ID)

@app.route('/load-image', methods=['POST'])
def load_image():
    raw = request.data.decode()
    # Block any requests to files
    if("file://" in raw.lower()):
        return jsonify({'error': f'Invalid Request! '}), 400
    
    try:
        # Handle JSON
        data = json.loads(raw)
        img_id = str(data.get('id'))
        if img_id not in IMAGES:
            return jsonify({'error': f'Invalid ID: {img_id} '}), 400
        return jsonify(IMAGES[img_id])
    except json.JSONDecodeError:
        # Handle XML
        data = ET.fromstring(raw.encode(), parser=parser)
        print(raw)
        id_element = data.find('.//id')
        img_id = id_element.text.strip() if id_element is not None else None
        if img_id not in IMAGES:
            return jsonify({'error': f'Invalid ID: {img_id} '}), 400
        return jsonify(IMAGES[img_id])

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, request, jsonify
import pdfplumber
import io
import base64
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/extract-table', methods=['POST'])
def extract_table():
    """Extract table from PDF"""
    try:
        data = request.json
        pdf_base64 = data.get('pdf_base64')
        
        if not pdf_base64:
            return jsonify({'error': 'No PDF provided'}), 400
        
        logger.info("Extracting table from PDF...")
        
        # Decode base64 to bytes
        pdf_bytes = base64.b64decode(pdf_base64)
        
        # Extract table using pdfplumber
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            page = pdf.pages[0]
            table = page.extract_table()
            
            if not table:
                logger.warning("No table found in PDF")
                return jsonify({'error': 'No table found'}), 400
            
            # Parse table into products
            products = parse_table(table)
            
            logger.info(f"Successfully extracted {len(products)} products")
            
            return jsonify({
                'success': True,
                'products': products,
                'product_count': len(products)
            })
    
    except Exception as e:
        logger.error(f"Error extracting table: {str(e)}")
        return jsonify({'error': str(e)}), 500

def parse_table(table):
    """Parse table into products"""
    products = []
    
    # Skip header row (first row)
    for row in table[1:]:
        if not row or not row[0]:
            continue
        
        # Row format: [Concepte, Unitats, Safates, Quilos, Caixes]
        product_name = row[0].strip()
        
        # Skip empty rows or footer
        if not product_name or 'TRUQUEU' in product_name or 'TELEFONS' in product_name:
            continue
        
        # Extract quantities
        unitats = parse_number(row[1]) if len(row) > 1 else 0
        safates = parse_number(row[2]) if len(row) > 2 else 0
        quilos = parse_number(row[3]) if len(row) > 3 else 0
        caixes = parse_number(row[4]) if len(row) > 4 else 0
        
        products.append({
            'name': product_name,
            'unitats': unitats,
            'safates': safates,
            'quilos': quilos,
            'caixes': caixes
        })
    
    return products

def parse_number(value):
    """Parse number from string"""
    if not value:
        return 0
    
    try:
        # Remove whitespace and convert to float
        return float(str(value).strip().replace(',', '.'))
    except:
        return 0

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)


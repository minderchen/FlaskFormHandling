from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Capture ALL form and query data dynamically
    all_data = {**request.args.to_dict(), **request.form.to_dict()}
    
    # Get the source URL from our hidden field OR the header
    source_url = all_data.get('source_url') or request.referrer or 'Direct Access'
    
    # Remove source_url from the display list so it doesn't show in the OL
    all_data.pop('source_url', None)
    
    # Generate list items dynamically
    items_html = "".join([f"<li><strong>{k}</strong>: {v}</li>" for k, v in all_data.items()])

    template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Form Data Processor</title>
        <style>
            :root {
                --primary: #6366f1;
                --bg: #0f172a;
                --card: #1e293b;
                --text: #f8fafc;
            }
            body { 
                font-family: 'Inter', system-ui, sans-serif; 
                background: var(--bg); 
                color: var(--text); 
                display: flex; 
                justify-content: center; 
                padding: 4rem 2rem;
            }
            .container { 
                background: var(--card); 
                padding: 2.5rem; 
                border-radius: 1rem; 
                box-shadow: 0 25px 50px -12px rgba(0,0,0,0.5); 
                border: 1px solid rgba(255,255,255,0.1); 
                width: 100%;
                max-width: 600px;
            }
            h1 { color: var(--primary); font-size: 1.5rem; margin-bottom: 2rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 1rem; }
            ol { list-style: decimal-leading-zero; padding-left: 1.25rem; }
            li { margin-bottom: 0.75rem; padding: 0.5rem; background: rgba(255,255,255,0.03); border-radius: 0.5rem; font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; }
            strong { color: var(--primary); }
            .empty { color: #94a3b8; font-style: italic; }
            .footer { margin-top: 2rem; text-align: center; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; }
            .url-link { color: var(--primary); text-decoration: none; font-size: 0.8rem; word-break: break-all; font-family: monospace; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Dynamic Parameters Received</h1>
            {% if items_html %}
                <ol>
                    {{ items_html | safe }}
                </ol>
            {% else %}
                <p class="empty">No parameters submitted.</p>
            {% endif %}
            
            <div class="footer">
                 <p style="font-size: 0.8rem; color: #94a3b8; margin-bottom: 0.5rem;">Submitted from:</p>
                 <a href="{{ source_url }}" class="url-link">{{ source_url }}</a>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(template, items_html=items_html, source_url=source_url)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

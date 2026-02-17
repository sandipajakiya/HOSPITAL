import re
import os

directory = r"c:\Users\hp\Desktop\Nexvity\PORTFOLIOS\hospital"
files = ["index.html", "About.html", "Appointment.html", "Departments.html"]

def modify_file(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    print(f"Processing {os.path.basename(path)}...")
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # 1. Remove the 'more-templates' and 'access-paas' block between footer and script
        # Pattern: look for </footer>, then any content (lazy), then <script
        # We capture </footer> and <script to put them back.
        pattern_remove = r'(</footer>)([\s\S]*?)(<script)'
        
        # We want to make sure we are removing the right thing. 
        # The content usually starts with <a ... class="more-templates... or <div ... class="access-paas...
        # So we can be safer by checking if the middle group contains 'more-templates' or 'access-paas'
        # But looking at the file, it's directly there.
        
        # We'll use a callback to verify content before removing
        def remove_callback(match):
            footer, middle, script = match.groups()
            if 'more-templates' in middle or 'access-paas' in middle:
                print("  Removed template overlays (more-templates / access-paas).")
                return footer + '\n' + script
            
            # If not found (maybe already removed?), return as is or check
            return match.group(0)

        new_content = re.sub(pattern_remove, remove_callback, content, count=1)
        
        # 2. Add CSS to hide .w-webflow-badge
        # We can add this to the <head>. We prefer adding it before </head>.
        # We'll check if it's already there to avoid duplication.
        style_injection = '<style>.w-webflow-badge, .w-webflow-badge-bottom-left { display: none !important; visibility: hidden !important; opacity: 0 !important; }</style>'
        
        if style_injection not in new_content:
            new_content = new_content.replace('</head>', f'{style_injection}</head>')
            print("  Added CSS to hide Webflow badge.")
            
        if content != new_content:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_content)
            print("  Messages saved.")
        else:
            print("  No changes made (overlays might be already removed).")
            
    except Exception as e:
        print(f"Error processing {path}: {e}")

for filename in files:
    modify_file(os.path.join(directory, filename))

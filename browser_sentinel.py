# browser_sentinel.py
# CYBERDUDEBIVASH Browser Sentinel
# Copyright © 2026 Cyberdudebivash Authority
# All rights reserved worldwide.
# Author: Bivash Kumar N. (Founder, Cyberdudebivash Authority)
# Contact: iambivash@cyberdudebivash.com
# License: Proprietary – see LICENSE.txt

import os
import json
import platform
from datetime import datetime
import pytz
import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
import threading
from cryptography.fernet import Fernet

class CyberDudeBivashBrowserSentinel:
    """
    Browser extension risk scanner with zero-trust design.
    Detects risky permissions especially dangerous for crypto wallets.
    """

    def __init__(self):
        self.encrypt_reports = os.getenv('ENCRYPT_REPORTS', 'false').lower() == 'true'
        self.encryption_key = os.getenv('ENCRYPTION_KEY')  # Base64 Fernet key

        if self.encrypt_reports and not self.encryption_key:
            raise ValueError("ENCRYPTION_KEY required when ENCRYPT_REPORTS=true")

    def get_chrome_extensions(self):
        """Locate and parse Chrome/Edge extensions folder (most common for crypto users)."""
        system = platform.system()
        if system == "Windows":
            base = os.path.expanduser(r"~\AppData\Local\Google\Chrome\User Data\Default\Extensions")
        elif system == "Darwin":  # macOS
            base = os.path.expanduser("~/Library/Application Support/Google/Chrome/Default/Extensions")
        else:  # Linux
            base = os.path.expanduser("~/.config/google-chrome/Default/Extensions")

        if not os.path.exists(base):
            return {"error": f"Extensions folder not found: {base}"}

        extensions = []
        risky_permissions = [
            "clipboardRead", "clipboardWrite", "storage", "unlimitedStorage",
            "webRequest", "webRequestBlocking", "tabs", "activeTab", "*://*/*",
            "identity", "<all_urls>"
        ]

        for ext_id in os.listdir(base):
            ext_dir = os.path.join(base, ext_id)
            if os.path.isdir(ext_dir):
                # Find manifest in first version subfolder or directly
                version_dirs = [d for d in os.listdir(ext_dir) if os.path.isdir(os.path.join(ext_dir, d))]
                if version_dirs:
                    manifest_path = os.path.join(ext_dir, version_dirs[0], "manifest.json")
                else:
                    manifest_path = os.path.join(ext_dir, "manifest.json")

                if os.path.exists(manifest_path):
                    try:
                        with open(manifest_path, 'r', encoding='utf-8') as f:
                            manifest = json.load(f)
                        name = manifest.get("name", "Unknown Extension")
                        version = manifest.get("version", "Unknown")
                        permissions = manifest.get("permissions", [])
                        host_permissions = manifest.get("host_permissions", [])
                        all_perms = permissions + host_permissions

                        risk_level = "High" if any(p in all_perms for p in risky_permissions) else "Low"
                        risk_summary = f"{len(all_perms)} permissions, {len(host_permissions)} hosts"

                        extensions.append({
                            "id": ext_id,
                            "name": name,
                            "version": version,
                            "permissions": all_perms,
                            "risk_level": risk_level,
                            "risk_summary": risk_summary
                        })
                    except Exception:
                        pass  # Skip broken manifests

        return extensions

    def generate_report(self, extensions: list) -> str:
        ist = pytz.timezone('Asia/Kolkata')
        current_time = datetime.now(ist).strftime("%Y-%m-%d %H:%M:%S %Z")

        high_risk_count = sum(1 for e in extensions if e.get('risk_level') == 'High')

        report = f"""
CYBERDUDEBIVASH BROWSER SENTINEL REPORT
Copyright © 2026 Cyberdudebivash Authority. All rights reserved.
This software is provided for ethical and educational purposes only.
Unauthorized use for malicious activities is prohibited.
Contact: iambivash@cyberdudebivash.com

Scan Target: Current Browser Profile
Scan Date: {current_time}

TOTAL EXTENSIONS FOUND: {len(extensions)}
HIGH-RISK EXTENSIONS: {high_risk_count} (review immediately!)

DETAILED RESULTS:
{json.dumps(extensions, indent=2)}

RECOMMENDATIONS:
• Remove or disable any High-risk extensions — especially those with broad permissions or unknown publishers
• Use only verified extensions from official stores
• Regularly audit extensions for updates & permissions
• Consider extension managers or sandboxing for crypto wallets

END OF REPORT
"""
        return report.strip()

    def encrypt_report(self, report_text: str) -> str:
        if not self.encryption_key:
            return report_text
        f = Fernet(self.encryption_key.encode())
        encrypted = f.encrypt(report_text.encode())
        return encrypted.decode()


class BrowserSentinelGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CYBERDUDEBIVASH Browser Sentinel")
        self.root.geometry("1000x700")
        self.root.configure(bg="#0d1117")

        tk.Label(root, text="CYBERDUDEBIVASH Browser Sentinel", font=("Consolas", 20, "bold"), fg="#00ff41", bg="#0d1117").pack(pady=15)

        self.result_text = scrolledtext.ScrolledText(root, height=30, width=110, font=("Consolas", 11), bg="#161b22", fg="#c9d1d9", wrap=tk.WORD)
        self.result_text.pack(padx=20, pady=10, fill="both", expand=True)

        btn_frame = tk.Frame(root, bg="#0d1117")
        btn_frame.pack(pady=15)

        self.scan_btn = tk.Button(btn_frame, text="SCAN BROWSER EXTENSIONS NOW", command=self.start_scan, font=("Consolas", 12, "bold"), bg="#00ff41", fg="black", width=30)
        self.scan_btn.pack(side=tk.LEFT, padx=10)

        self.save_btn = tk.Button(btn_frame, text="SAVE REPORT", command=self.save_report, font=("Consolas", 12), bg="#1f6feb", fg="white", width=20)
        self.save_btn.pack(side=tk.LEFT, padx=10)

        self.report_content = ""
        self.scanner = CyberDudeBivashBrowserSentinel()

    def log(self, message, color="white"):
        self.result_text.insert(tk.END, message + "\n", f"color_{color}")
        self.result_text.tag_config(f"color_{color}", foreground=color)
        self.result_text.see(tk.END)

    def start_scan(self):
        self.scan_btn.config(state="disabled", text="SCANNING...")
        self.result_text.delete(1.0, tk.END)
        self.log("Starting CYBERDUDEBIVASH Browser Sentinel Scan...", "green")
        threading.Thread(target=self.run_scan, daemon=True).start()

    def run_scan(self):
        try:
            self.log("Scanning Chrome/Edge extensions folder...", "cyan")
            extensions = self.scanner.get_chrome_extensions()
            report = self.scanner.generate_report(extensions)

            if self.scanner.encrypt_reports:
                report = self.scanner.encrypt_report(report)
                self.log("Report encrypted with provided key.", "yellow")

            self.report_content = report
            self.log("\n" + report, "white")
            self.log("\nScan complete! Click SAVE REPORT to export.", "green")

        except Exception as e:
            self.log(f"ERROR: {str(e)}", "red")
            messagebox.showerror("Scan Error", str(e))

        self.scan_btn.config(state="normal", text="SCAN BROWSER EXTENSIONS NOW")

    def save_report(self):
        if not self.report_content:
            messagebox.showinfo("No Report", "Run a scan first!")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("JSON files", "*.json"), ("All files", "*.*")],
            title="Save Browser Sentinel Report"
        )
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(self.report_content)
                messagebox.showinfo("Success", f"Report saved to:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Save Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = BrowserSentinelGUI(root)
    root.mainloop()
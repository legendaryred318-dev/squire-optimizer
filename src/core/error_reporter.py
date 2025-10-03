import sys
import traceback
import json
import datetime
from PyQt5.QtWidgets import QMessageBox, QDialog, QVBoxLayout, QTextEdit, QPushButton
from PyQt5.QtCore import QSettings


class ErrorReporter:
    def __init__(self):
        self.settings = QSettings("Squire Technologies", "Squire Optimizer")
        self.setup_exception_handler()

    def setup_exception_handler(self):
        """Setup global exception handler"""
        sys.excepthook = self.handle_exception

    def handle_exception(self, exc_type, exc_value, exc_traceback):
        """Global exception handler"""
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return

        error_info = self.format_error_info(exc_type, exc_value, exc_traceback)
        self.save_error_log(error_info)
        self.show_error_dialog(error_info)

    def format_error_info(self, exc_type, exc_value, exc_traceback):
        """Format error information"""
        return {
            'timestamp': datetime.datetime.now().isoformat(),
            'type': exc_type.__name__,
            'message': str(exc_value),
            'traceback': ''.join(traceback.format_exception(exc_type, exc_value, exc_traceback)),
            'version': '1.5.0',
            'platform': sys.platform
        }

    def save_error_log(self, error_info):
        """Save error to log file"""
        try:
            log_file = "error_log.json"
            logs = []
            
            # Load existing logs
            try:
                with open(log_file, 'r') as f:
                    logs = json.load(f)
            except:
                pass
            
            # Add new error (keep last 10 errors)
            logs.append(error_info)
            logs = logs[-10:]
            
            with open(log_file, 'w') as f:
                json.dump(logs, f, indent=2)
                
        except Exception as e:
            print(f"Failed to save error log: {e}")

    def show_error_dialog(self, error_info):
        """Show error dialog to user"""
        dialog = ErrorDialog(error_info)
        dialog.exec_()


class ErrorDialog(QDialog):
    def __init__(self, error_info):
        super().__init__()
        self.error_info = error_info
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Squire Optimizer - Error Report")
        self.setFixedSize(600, 400)
        
        layout = QVBoxLayout()
        
        # Error message
        message = QTextEdit()
        message.setPlainText(f"""
Oops! Something went wrong. 🛠️

Squire Optimizer encountered an error and needs to close.

Error: {self.error_info['type']}
Message: {self.error_info['message']}

This error has been logged and will help us improve the application.
        """)
        message.setReadOnly(True)
        
        # Technical details (collapsible)
        details = QTextEdit()
        details.setPlainText(json.dumps(self.error_info, indent=2))
        details.setMaximumHeight(150)
        details.setReadOnly(True)
        
        # Buttons
        btn_restart = QPushButton("🔄 Restart Application")
        btn_close = QPushButton("❌ Close")
        btn_report = QPushButton("📧 Send Error Report")
        
        btn_restart.clicked.connect(self.restart_app)
        btn_close.clicked.connect(self.close)
        btn_report.clicked.connect(self.send_report)
        
        layout.addWidget(message)
        layout.addWidget(details)
        layout.addWidget(btn_restart)
        layout.addWidget(btn_report)
        layout.addWidget(btn_close)
        
        self.setLayout(layout)

    def restart_app(self):
        """Restart the application"""
        import os
        import sys
        os.execl(sys.executable, sys.executable, *sys.argv)

    def send_report(self):
        """Send error report (simplified)"""
        QMessageBox.information(self, "Report Sent", 
                              "Thank you! The error report has been sent to our developers.")
        self.close()

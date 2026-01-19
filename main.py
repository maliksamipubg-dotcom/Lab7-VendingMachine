"""
BrewCast - AI Sales Predictor & Analytics
Main Application Entry Point
"""

import customtkinter as ctk
from tkinter import messagebox
from data_loader import DataLoader
from model_trainer import ModelTrainer
from ui.navigation import NavigationBar
from ui.dashboard import Dashboard
from ui.prediction import PredictionView
from ui.product_analytics import ProductAnalytics
from ui.peak_hours import PeakHoursView
from ui.marketing import MarketingView
from ui.data_entry import DataEntryView

# Set theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class BrewCastApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.title("BrewCast - AI Sales Predictor & Analytics")
        self.geometry("1400x900")
        
        # Initialize components
        self.data_loader = DataLoader()
        self.model_trainer = ModelTrainer()
        
        # Load sample data only if no saved data exists
        if self.data_loader.get_data() is None:
            print("Loading sample data for first time...")
            self.data_loader.load_sample_transactions()
            self.data_loader.save_data()
        
        print(f"Loaded {len(self.data_loader.get_data())} transactions")
        
        # Create UI components
        self.create_ui()
        
    def create_ui(self):
        """Create the main UI structure"""
        # Navigation bar
        self.nav_bar = NavigationBar(self, self.show_view)
        
        # Main content frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#0f0f1e")
        self.main_frame.pack(side="right", fill="both", expand=True)
        
        # Initialize views
        self.views = {
            'dashboard': Dashboard(self.main_frame, self.data_loader),
            'predict': PredictionView(self.main_frame, self.data_loader, self.model_trainer),
            'product': ProductAnalytics(self.main_frame, self.data_loader),
            'peak_hours': PeakHoursView(self.main_frame, self.data_loader),
            'marketing': MarketingView(self.main_frame, self.data_loader),
            'data_entry': DataEntryView(self.main_frame, self.data_loader)
        }
        
        # Show default view
        self.show_view('dashboard')
        
    def show_view(self, view_name):
        """Switch between different views"""
        try:
            # Hide all views
            for view in self.views.values():
                view.hide()
            
            # Show selected view
            if view_name == 'upload':
                self.data_loader.upload_data(self.on_data_loaded)
            else:
                self.views[view_name].show()
        except Exception as e:
            messagebox.showerror("View Error", f"Error loading view:\n{str(e)}")
            print(f"View error: {str(e)}")
    
    def on_data_loaded(self):
        """Callback when new data is loaded"""
        # Reset model training state
        self.model_trainer.is_trained = False
        
        messagebox.showinfo(
            "Data Loaded",
            "New data loaded successfully!\n\nThe AI model will retrain when you visit the Prediction page."
        )
        
        # Refresh all views with new data
        for view in self.views.values():
            if hasattr(view, 'refresh'):
                view.refresh()
        
        # Show dashboard
        self.show_view('dashboard')

def run_app():
    app = BrewCastApp()
    app.mainloop()


if __name__ == "__main__":
    run_app()
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFrame, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from src.gui.theme import F1_DARK


class InsightsMenu(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("F1 Insights")
        self.setGeometry(50, 50, 320, 620)
        self.setStyleSheet(F1_DARK)

        # Keep references to opened windows
        self.opened_windows = []

        self.setup_ui()
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        header = self.create_header()
        main_layout.addWidget(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)

        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(4)
        content_layout.setContentsMargins(12, 12, 12, 12)

        content_layout.addWidget(self.create_category_section(
            "Example Insights",
            [
                ("Example Insight Window", "Launch an example insight window", self.launch_example_window),
            ]
        ))

        content_layout.addWidget(self.create_category_section(
            "Live Telemetry",
            [
                ("Telemetry Stream Viewer", "View raw telemetry data", self.launch_telemetry_viewer),
                ("Driver Live Telemetry", "Speed, gear, throttle & braking for a selected driver", self.launch_driver_telemetry),
                ("Live Tyre Strategy", "Live tyre stints and pit stop timeline per driver", self.launch_tyre_strategy),
            ]
        ))

        content_layout.addWidget(self.create_category_section(
            "Track",
            [
                ("Track Position Map", "Live driver positions on real or circular track map", self.launch_track_position),
            ]
        ))

        content_layout.addWidget(self.create_category_section(
            "Race Events",
            [
                ("Race Control Feed", "Live FIA flags, penalties, safety car and DRS status", self.launch_race_control_feed),
            ]
        ))

        content_layout.addStretch()

        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

        footer = self.create_footer()
        main_layout.addWidget(footer)
    
    def create_header(self):
        header = QFrame()
        header.setFrameShape(QFrame.NoFrame)
        header.setStyleSheet("background-color: #111111; border-bottom: 1px solid #2a2a2a;")
        header.setFixedHeight(64)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(16, 0, 16, 0)

        title = QLabel("F1 INSIGHTS")
        title.setFont(QFont("Arial", 17, QFont.Bold))
        title.setStyleSheet("color: #ffffff; letter-spacing: 3px; background: transparent;")

        accent = QLabel("●")
        accent.setStyleSheet("color: #e10600; font-size: 9px; background: transparent;")
        accent.setFixedWidth(14)

        layout.addWidget(title)
        layout.addWidget(accent)
        layout.addStretch()

        return header

    def create_footer(self):
        footer = QFrame()
        footer.setFrameShape(QFrame.NoFrame)
        footer.setStyleSheet("background-color: #111111; border-top: 1px solid #2a2a2a;")
        footer.setFixedHeight(44)

        layout = QHBoxLayout(footer)
        layout.setContentsMargins(12, 0, 12, 0)

        info_label = QLabel("Requires telemetry stream")
        info_label.setFont(QFont("Arial", 10))
        info_label.setStyleSheet("color: #555555; background: transparent;")
        layout.addWidget(info_label)

        layout.addStretch()

        close_btn = QPushButton("Close")
        close_btn.setFixedWidth(80)
        close_btn.setFixedHeight(28)
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)

        return footer

    def create_category_section(self, category_name, insights):
        section = QFrame()
        section.setFrameShape(QFrame.NoFrame)
        section.setStyleSheet("background: transparent;")

        layout = QVBoxLayout(section)
        layout.setSpacing(4)
        layout.setContentsMargins(0, 8, 0, 4)

        category_label = QLabel(category_name.upper())
        category_label.setFont(QFont("Arial", 10, QFont.Bold))
        category_label.setStyleSheet(
            "color: #888888; letter-spacing: 2px; "
            "border-bottom: 1px solid #2a2a2a; padding-bottom: 6px; background: transparent;"
        )
        layout.addWidget(category_label)

        for name, description, callback in insights:
            btn = self.create_insight_button(name, description, callback)
            layout.addWidget(btn)

        return section

    def create_insight_button(self, name, description, callback):
        button = QPushButton()
        button.setCursor(Qt.PointingHandCursor)
        button.setMinimumHeight(54)

        btn_layout = QVBoxLayout()
        btn_layout.setSpacing(2)
        btn_layout.setContentsMargins(8, 6, 8, 6)

        name_label = QLabel(name)
        name_label.setFont(QFont("Arial", 12, QFont.Bold))
        name_label.setStyleSheet("color: #ffffff; background: transparent;")

        desc_label = QLabel(description)
        desc_label.setFont(QFont("Arial", 10))
        desc_label.setStyleSheet("color: #888888; background: transparent;")
        desc_label.setWordWrap(True)

        btn_layout.addWidget(name_label)
        btn_layout.addWidget(desc_label)

        button.setLayout(btn_layout)
        button.clicked.connect(callback)

        return button
    
    # Insight launch methods (placeholders for now)
    
    def launch_example_window(self):
        print("🚀 Launching: Example Insight Window")
        # Open the Example PitWallWindow
        from src.insights.example_pit_wall_window import ExamplePitWallWindow
        example_window = ExamplePitWallWindow()
        example_window.show()
        # Keep reference to prevent garbage collection
        self.opened_windows.append(example_window)

    def launch_driver_telemetry(self):
        print("🚀 Launching: Driver Live Telemetry")
        from src.insights.driver_telemetry_window import DriverTelemetryWindow
        window = DriverTelemetryWindow()
        window.show()
        self.opened_windows.append(window)

    def launch_track_position(self):
        print("🚀 Launching: Track Position Map")
        from src.insights.track_position_window import TrackPositionWindow
        window = TrackPositionWindow()
        window.show()
        self.opened_windows.append(window)

    def launch_race_control_feed(self):
        print("🚀 Launching: Race Control Feed")
        from src.insights.race_control_feed_window import RaceControlFeedWindow
        window = RaceControlFeedWindow()
        window.show()
        self.opened_windows.append(window)

    def launch_telemetry_viewer(self):
        print("🚀 Launching: Telemetry Stream Viewer")
        try:
            import subprocess
            import sys
            subprocess.Popen([sys.executable, "-m", "src.insights.telemetry_stream_viewer"])
        except Exception as e:
            print(f"Failed to launch telemetry viewer: {e}")
            self.show_placeholder_message("Telemetry Stream Viewer")
    
    def launch_speed_monitor(self):
        print("🚀 Launching: Speed Monitor")
        self.show_placeholder_message("Speed Monitor")
    
    def launch_position_tracker(self):
        print("🚀 Launching: Position Tracker")
        self.show_placeholder_message("Position Tracker")
    
    def launch_tyre_strategy(self):
        print("🚀 Launching: Live Tyre Strategy")
        from src.insights.tyre_strategy_window import TyreStrategyWindow
        window = TyreStrategyWindow()
        window.show()
        self.opened_windows.append(window)
    
    def launch_pit_analysis(self):
        print("🚀 Launching: Pit Stop Analysis")
        self.show_placeholder_message("Pit Stop Analysis")
    
    def launch_gap_analysis(self):
        print("🚀 Launching: Gap Analysis")
        self.show_placeholder_message("Gap Analysis")
    
    def launch_sector_times(self):
        print("🚀 Launching: Sector Times")
        self.show_placeholder_message("Sector Times")
    
    def launch_lap_evolution(self):
        print("🚀 Launching: Lap Time Evolution")
        self.show_placeholder_message("Lap Time Evolution")
    
    def launch_top_speed(self):
        print("🚀 Launching: Top Speed Tracker")
        self.show_placeholder_message("Top Speed Tracker")
    
    def launch_flag_tracker(self):
        print("🚀 Launching: Flag Tracker")
        self.show_placeholder_message("Flag Tracker")
    
    def launch_overtake_counter(self):
        print("🚀 Launching: Overtake Counter")
        self.show_placeholder_message("Overtake Counter")
    
    def launch_drs_usage(self):
        print("🚀 Launching: DRS Usage")
        self.show_placeholder_message("DRS Usage")
    
    def show_placeholder_message(self, insight_name):
        from PySide6.QtWidgets import QMessageBox
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Coming Soon")
        msg.setIcon(QMessageBox.Information)
        msg.setText(f"{insight_name} will be available soon!")
        msg.setInformativeText(
            "This insight is planned for a future release.\n\n"
            "Developers can use PitWallWindow to create custom insights.\n"
            "See docs/PitWallWindow.md for more information."
        )
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec()


def launch_insights_menu():
    # Check if QApplication instance already exists
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    
    menu = InsightsMenu()
    menu.show()
    
    return menu


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("F1 Insights Menu")
    
    menu = InsightsMenu()
    menu.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

import os
import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget,
    QListWidget, QFrame, QTabWidget, QFileDialog, QGridLayout,
    QScrollArea
)
from PyQt5.QtCore import Qt, QTimer, QCoreApplication
from PyQt5.QtGui import QPixmap, QFont, QIcon, QImage

# 设置 Qt 平台插件路径
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = \
    r'C:\Users\pc\anaconda3\Lib\site-packages\qt5_applications\Qt\plugins\platforms'

qt_bin = r'C:\Users\pc\anaconda3\Lib\site-packages\PyQt5\Qt\bin'
os.environ['PATH'] = qt_bin + os.pathsep + os.environ.get('PATH', '')

# 全局样式表 - 美化所有页面
STYLE_SHEET = """
    /* 窗口背景和字体 */
    QWidget {
        background-color: #f5f5f5;
        font-family: "微软雅黑";
    }

    /* 标签样式 */
    QLabel {
        color: #2A5D67; 
        font-size: 14px;
    }

    /* 输入框样式 */
    QLineEdit {
        border: 2px solid #B6D3C5;
        border-radius: 10px;
        padding: 12px;
        font-size: 14px;
        background: rgba(255,255,255,0.8);
        margin-bottom: 15px;
    }
    QLineEdit:focus {
        border: 2px solid #4CAF50;
    }

    /* 按钮通用样式 */
    QPushButton {
        background-color: #2A5D67;
        color: white; 
        border: none;
        border-radius: 15px;
        padding: 12px 30px;
        font-size: 14px;
        min-width: 120px;
        margin: 10px;
    }
    QPushButton:hover {
        background-color: #1E484E;
    }
    QPushButton:disabled {
        background-color: #cccccc;
    }

    /* 笔记本选项卡样式 */
    QTabWidget::pane {
        border-top: 2px solid #2A5D67;
        background: rgba(246,251,247,0.9);
        border-radius: 10px;
    }
    QTabBar::tab {
        background: #E0F0E9;
        color: #2A5D67;
        padding: 8px 20px;
        border-radius: 10px;
        margin: 5px;
    }
    QTabBar::tab:selected {
        background: #F6FBF7;
        color: #1E484E;
        border: 2px solid #4CAF50;
    }

    /* 列表框美化 */
    QListWidget {
        background: white;
        border: 1px solid #B6D3C5;
        border-radius: 10px;
        padding: 10px;
        margin-top: 20px;
    }
    QListWidget::item {
        padding: 12px;
        border-bottom: 1px solid #E0F0E9;
        font-size: 16px;
        color: #2A5D67;
    }

    /* 用于侧边栏导航 */
    QFrame {
        background-color: rgba(255, 255, 255, 0.85);
        border-radius: 10px;
        border: 1px solid #B6D3C5;
        padding: 15px;
        margin: 15px;
    }

    /* 其他组件 */
    QGridLayout {
        background: transparent;
    }

    /* 滚动区域相关 */
    QScrollArea {
        border: none;
    }
    QScrollArea QWidget {
        background: #f5f5f5;
    }
    QScrollBar:vertical {
        background: #E0F0E9;
        width: 10px;
    }
    QScrollBar::handle:vertical {
        background: #B6D3C5;
        min-height: 30px;
        border-radius: 5px;
    }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0;
    }
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
        background: none;
    }
"""

class AuthWidget(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.initUI()

    def initUI(self):
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(40, 20, 40, 30)
        self.main_layout.setSpacing(15)
        self.setLayout(self.main_layout)

    def create_input_field(self, placeholder="", is_password=False):
        input_field = QLineEdit()
        input_field.setPlaceholderText(placeholder)
        if is_password:
            input_field.setEchoMode(QLineEdit.Password)
        return input_field

class LoginPage(AuthWidget):
    def __init__(self, stacked_widget):
        super().__init__(stacked_widget)
        self.verification_code = None
        self.timer = QTimer()
        self.remaining_time = 60

    def initUI(self):
        super().initUI()
        self.setWindowTitle('用户登录')

        self.tabs = QTabWidget()
        self.tabs.setFont(QFont("微软雅黑", 10))

        self.tabs.addTab(self.create_password_login_tab(), "🔑 密码登录")
        self.tabs.addTab(self.create_sms_login_tab(), "📱 短信登录")
        self.tabs.addTab(self.create_qr_login_tab(), "🔒 安全登录")

        self.main_layout.addWidget(self.tabs)

    def create_password_login_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.username_input = self.create_input_field("请输入账号")
        self.password_input = self.create_input_field("请输入密码", is_password=True)

        login_btn = QPushButton("立即登录")
        login_btn.clicked.connect(self.check_password_login)

        register_link = QPushButton("没有账号？立即注册")
        register_link.setStyleSheet("background: transparent; color: #2196F3; font-size: 14px;")
        register_link.clicked.connect(self.go_to_register_page)

        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addWidget(login_btn)
        layout.addWidget(register_link)
        tab.setLayout(layout)
        return tab

    def create_sms_login_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.phone_input = self.create_input_field("请输入手机号码")
        self.code_input = self.create_input_field("请输入验证码")

        self.send_code_btn = QPushButton("发送验证码")
        self.send_code_btn.clicked.connect(self.send_verification_code)

        login_btn = QPushButton("立即登录")
        login_btn.clicked.connect(self.check_sms_login)

        code_layout = QHBoxLayout()
        code_layout.addWidget(self.code_input)
        code_layout.addWidget(self.send_code_btn)

        layout.addWidget(self.phone_input)
        layout.addLayout(code_layout)
        layout.addWidget(login_btn)
        tab.setLayout(layout)
        return tab

    def create_qr_login_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        qr_label = QLabel("请使用APP扫描二维码登录")
        qr_label.setStyleSheet("color: #666; font-size: 14px;")

        qr_image = QLabel()
        try:
            pixmap = QPixmap("qr_code.png").scaled(200, 200, Qt.KeepAspectRatio)
        except:
            pixmap = QPixmap().fromImage(QImage())
        qr_image.setPixmap(pixmap)

        layout.addWidget(qr_label)
        layout.addWidget(qr_image)
        tab.setLayout(layout)
        return tab

    def send_verification_code(self):
        phone = self.phone_input.text()
        if len(phone) != 11 or not phone.isdigit():
            QMessageBox.warning(self, '错误', '请输入有效的手机号码')
            return

        self.verification_code = f"{random.randint(1000, 9999)}"
        self.send_code_btn.setEnabled(False)
        self.timer.timeout.connect(self.update_countdown)
        self.timer.start(1000)

        QMessageBox.information(self, '发送成功', f"验证码已发送至：{phone}\n验证码：{self.verification_code}")

    def update_countdown(self):
        self.remaining_time -= 1
        self.send_code_btn.setText(f"重新发送({self.remaining_time}s)")
        if self.remaining_time <= 0:
            self.timer.stop()
            self.send_code_btn.setEnabled(True)
            self.send_code_btn.setText("发送验证码")
            self.remaining_time = 60

    def check_password_login(self):
        if self.username_input.text() == "A" and self.password_input.text() == "A":
            self.handle_login_success()
        else:
            QMessageBox.warning(self, '登录失败', '账号或密码错误')

    def check_sms_login(self):
        if self.code_input.text() == self.verification_code:
            self.handle_login_success()
        else:
            QMessageBox.warning(self, '登录失败', '验证码错误')

    def handle_login_success(self):
        self.clear_inputs()
        self.stacked_widget.setCurrentIndex(2)

    def clear_inputs(self):
        self.username_input.clear()
        self.password_input.clear()
        self.phone_input.clear()
        self.code_input.clear()

    def go_to_register_page(self):
        self.stacked_widget.setCurrentIndex(1)

class RegisterPage(AuthWidget):
    def __init__(self, stacked_widget):
        super().__init__(stacked_widget)

    def initUI(self):
        super().initUI()
        self.setWindowTitle('用户注册')

        title = QLabel("新用户注册")
        title.setStyleSheet("font-size: 24px; color: #333; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignCenter)

        self.username_input = self.create_input_field("设置登录账号")
        self.password_input = self.create_input_field("设置登录密码", True)
        self.confirm_password = self.create_input_field("确认登录密码", True)

        register_btn = QPushButton("立即注册")
        register_btn.clicked.connect(self.register_user)

        back_btn = QPushButton("返回登录")
        back_btn.setStyleSheet("background: #999; color: white; padding: 10px 20px;")
        back_btn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))

        self.main_layout.addWidget(title)
        self.main_layout.addWidget(self.username_input)
        self.main_layout.addWidget(self.password_input)
        self.main_layout.addWidget(self.confirm_password)
        self.main_layout.addWidget(register_btn)
        self.main_layout.addWidget(back_btn)

    def register_user(self):
        username = self.username_input.text()
        password = self.password_input.text()
        confirm = self.confirm_password.text()

        if not all([username, password, confirm]):
            QMessageBox.warning(self, '注册失败', '请填写所有必填项')
            return

        if password != confirm:
            QMessageBox.warning(self, '注册失败', '两次输入的密码不一致')
            return

        QMessageBox.information(self, '注册成功', f'账号 {username} 注册成功！')
        self.stacked_widget.setCurrentIndex(0)
        self.clear_inputs()

    def clear_inputs(self):
        self.username_input.clear()
        self.password_input.clear()
        self.confirm_password.clear()

class HerbSearchPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.initUI()

    def initUI(self):
        self.setWindowTitle("药材检索")
        self.setStyleSheet("background-color: #F0F8FF;")

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        self.setLayout(main_layout)

        back_button = QPushButton("返回")
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #2A5D67;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 120px;
                margin-bottom: 20px;
            }
            QPushButton:hover {
                background-color: #1E484E;
            }
        """)
        back_button.clicked.connect(self.go_back)
        main_layout.addWidget(back_button, alignment=Qt.AlignHCenter)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("请输入药材名称或功效")
        self.search_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #B6D3C5;
                border-radius: 20px;
                padding: 12px 20px;
                font-size: 16px;
                background: white;
                margin: 20px 0;
                max-width: 400px;
            }
            QLineEdit:focus {
                border: 2px solid #4CAF50;
            }
        """)
        main_layout.addWidget(self.search_input, alignment=Qt.AlignHCenter)

        search_button = QPushButton("检索")
        search_button.setStyleSheet("""
            QPushButton {
                background-color: #2A5D67;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 120px;
                margin-bottom: 20px;
            }
            QPushButton:hover {
                background-color: #1E484E;
            }
        """)
        search_button.clicked.connect(self.perform_search)
        main_layout.addWidget(search_button, alignment=Qt.AlignHCenter)

        self.result_area = QListWidget()
        self.result_area.setStyleSheet("""
            QListWidget {
                background: white;
                border: 1px solid #B6D3C5;
                border-radius: 10px;
                padding: 15px;
                margin-top: 20px;
                max-height: 200px;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #E0F0E9;
                font-size: 16px;
                color: #2A5D67;
            }
        """)
        main_layout.addWidget(self.result_area)

        recommend_label = QLabel("推荐草药")
        recommend_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                color: #2A5D67;
                font-weight: bold;
                margin: 30px 0 10px 0;
            }
        """)
        main_layout.addWidget(recommend_label, alignment=Qt.AlignHCenter)

        self.recommend_area = QListWidget()
        self.recommend_area.addItems([
            "当归 - 补血活血",
            "黄芪 - 补气升阳",
            "人参 - 大补元气",
            "枸杞 - 滋补肝肾",
            "甘草 - 益气补中"
        ])
        self.recommend_area.setStyleSheet("""
            QListWidget {
                background: white;
                border: 1px solid #B6D3C5;
                border-radius: 10px;
                padding: 15px;
                margin-top: 10px;
                max-height: 200px;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #E0F0E9;
                font-size: 16px;
                color: #2A5D67;
            }
        """)
        main_layout.addWidget(self.recommend_area)

    def perform_search(self):
        query = self.search_input.text()
        if not query:
            QMessageBox.warning(self, "检索失败", "请输入检索内容！")
            return

        results = [
            f"药材名称：{query}，功效：清热解毒",
            f"药材名称：{query}，功效：补气养血",
            f"药材名称：{query}，功效：祛风除湿"
        ]
        self.result_area.clear()
        self.result_area.addItems(results)

    def go_back(self):
        self.stacked_widget.setCurrentIndex(2)

class ImageRecognitionPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.initUI()

    def initUI(self):
        self.setWindowTitle("图像识别")
        self.setStyleSheet("""
            QWidget {
                background-color: #F5F5F5;
            }
        """)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        self.setLayout(main_layout)

        back_button = QPushButton("返回")
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #2AA198;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 120px;
                margin-bottom: 20px;
            }
            QPushButton:hover {
                background-color: #1E8449;
            }
        """)
        back_button.clicked.connect(self.go_back)
        main_layout.addWidget(back_button, alignment=Qt.AlignHCenter)

        take_photo_button = QPushButton("拍照检索")
        take_photo_button.setStyleSheet("""
            QPushButton {
                background-color: #45B39D;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 220px;
                margin-bottom: 20px;
            }
            QPushButton:hover {
                background-color: #1E8449;
            }
        """)
        take_photo_button.clicked.connect(self.take_photo)
        main_layout.addWidget(take_photo_button, alignment=Qt.AlignCenter)

        upload_button = QPushButton("本地图片上传")
        upload_button.setStyleSheet("""
            QPushButton {
                background-color: #45B39D;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 220px;
                margin-bottom: 20px;
            }
            QPushButton:hover {
                background-color: #1E8449;
            }
        """)
        upload_button.clicked.connect(self.upload_image)
        main_layout.addWidget(upload_button, alignment=Qt.AlignCenter)

    def go_back(self):
        self.stacked_widget.setCurrentIndex(2)

    def take_photo(self):
        QMessageBox.information(self, "拍照检索", "拍照功能暂未实现，请等待更新。")

    def upload_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "选择图片", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            QMessageBox.information(self, "图片上传", f"已选择图片：{file_path}")
        else:
            QMessageBox.warning(self, "图片上传", "未选择任何图片")

class SettingsPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.initUI()

    def initUI(self):
        self.setWindowTitle("设置")
        self.setStyleSheet("""
            QWidget {
                background-color: #F5F5F5;
            }
        """)

        main_layout = QHBoxLayout()
        self.setLayout(main_layout)

        nav_frame = QFrame()
        nav_frame.setFixedWidth(250)
        nav_frame.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-right: 1px solid #E0E0E0;
            }
        """)
        nav_layout = QVBoxLayout()

        back_button = QPushButton("返回")
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #2AA198;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 12px 30px;
                font-size: 16px;
                min-width: 120px;
                margin-bottom: 30px;
            }
            QPushButton:hover {
                background-color: #1E8449;
            }
        """)
        back_button.clicked.connect(self.go_back)
        nav_layout.addWidget(back_button)

        settings_categories = [
            ("账户信息", self.show_account_settings),
            ("偏好设置", self.show_preferences),
            ("安全设置", self.show_security),
            ("数据管理", self.show_data_management),
            ("应用与设备", self.show_apps_and_devices),
            ("帮助与支持", self.show_help_and_support),
        ]

        for category, callback in settings_categories:
            btn = QPushButton(category)
            btn.clicked.connect(callback)
            btn.setStyleSheet("""
                QPushButton {
                    border: none;
                    padding: 12px;
                    background: transparent;
                    color: #2A5D67;
                    text-align: left;
                    font-size: 14px;
                    margin: 10px;
                    padding-left: 30px;
                }
                QPushButton:hover {
                    background-color: #F0F8FF;
                    border-left: 5px solid #2A5D67;
                }
            """)
            nav_layout.addWidget(btn)

        nav_frame.setLayout(nav_layout)

        self.content_area = QStackedWidget()

        self.content_area.addWidget(self.create_account_settings())
        self.content_area.addWidget(self.create_preferences())
        self.content_area.addWidget(self.create_security_settings())
        self.content_area.addWidget(self.create_data_management())
        self.content_area.addWidget(self.create_apps_and_devices())
        self.content_area.addWidget(self.create_help_and_support())

        main_layout.addWidget(nav_frame)
        main_layout.addWidget(self.content_area)

    def go_back(self):
        self.stacked_widget.setCurrentIndex(2)

    def create_account_settings(self):
        container = QWidget()
        layout = QVBoxLayout()

        title = QLabel("账户信息")
        title.setStyleSheet("""
            QLabel {
                font-size: 24px;
                color: #2A5D67;
                font-weight: bold;
                margin-bottom: 30px;
                padding-left: 20px;
            }
        """)
        layout.addWidget(title)

        avatar_frame = QFrame()
        avatar_frame.setFixedSize(300, 200)
        avatar_frame.setStyleSheet("""
            QFrame {
                background: #FFFFFF;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 30px;
            }
        """)
        avatar_layout = QHBoxLayout()

        avatar_image = QLabel()
        avatar_image.setFixedSize(100, 100)
        try:
            pixmap = QPixmap("avatar/default_avatar.png").scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        except:
            pixmap = QPixmap().fromImage(QImage())
        avatar_image.setPixmap(pixmap)
        avatar_image.setStyleSheet("background: #E0F0E9; border-radius: 50%;")
        avatar_image.setAlignment(Qt.AlignCenter)

        upload_btn = QPushButton("上传头像")
        upload_btn.setStyleSheet("""
            QPushButton {
                background-color: #2AA198;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 10px 20px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1E8449;
            }
        """)
        upload_btn.clicked.connect(self.upload_avatar)

        avatar_layout.addWidget(avatar_image)
        avatar_layout.addWidget(upload_btn)
        avatar_frame.setLayout(avatar_layout)
        layout.addWidget(avatar_frame)

        details_box = QFrame()
        details_box.setStyleSheet("""
            QFrame {
                background: #FFFFFF;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 30px;
            }
        """)
        details_layout = QVBoxLayout()

        nickname_layout = QHBoxLayout()
        nickname_label = QLabel("昵称：")
        nickname_label.setStyleSheet("font-size: 16px; color: #2A5D67; margin-right: 10px;")
        nickname_input = QLineEdit()
        nickname_input.setPlaceholderText("请输入昵称")
        nickname_input.setStyleSheet("padding: 10px; border: 1px solid #B6D3C5; border-radius: 4px;")
        nickname_layout.addWidget(nickname_label)
        nickname_layout.addWidget(nickname_input)

        contact_layout = QHBoxLayout()
        contact_label = QLabel("联系方式：")
        contact_label.setStyleSheet("font-size: 16px; color: #2A5D67; margin-right: 10px;")
        contact_input = QLineEdit()
        contact_input.setPlaceholderText("请输入联系方式")
        contact_input.setStyleSheet("padding: 10px; border: 1px solid #B6D3C5; border-radius: 4px;")
        contact_layout.addWidget(contact_label)
        contact_layout.addWidget(contact_input)

        bio_layout = QHBoxLayout()
        bio_label = QLabel("个人简介：")
        bio_label.setStyleSheet("font-size: 16px; color: #2A5D67; margin-right: 10px;")
        bio_input = QLineEdit()
        bio_input.setPlaceholderText("写点介绍吧")
        bio_input.setStyleSheet("padding: 10px; border: 1px solid #B6D3C5; border-radius: 4px;")
        bio_layout.addWidget(bio_label)
        bio_layout.addWidget(bio_input)

        details_layout.addLayout(nickname_layout)
        details_layout.addLayout(contact_layout)
        details_layout.addLayout(bio_layout)
        details_layout.addStretch(1)
        details_box.setLayout(details_layout)

        layout.addWidget(details_box)
        container.setLayout(layout)
        return container

    def create_preferences(self):
        container = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("偏好设置", alignment=Qt.AlignHCenter))
        layout.addWidget(QLabel("界面主题:"))
        layout.addWidget(QPushButton("选择主题"))
        layout.addWidget(QLabel("语言选择:"))
        layout.addWidget(QPushButton("选择语言"))
        layout.addWidget(QLabel("通知偏好:"))
        layout.addWidget(QPushButton("设置通知偏好"))
        container.setLayout(layout)
        return container

    def create_security_settings(self):
        container = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("安全设置", alignment=Qt.AlignHCenter))
        layout.addWidget(QLabel("修改密码:"))
        layout.addWidget(QLineEdit())
        layout.addWidget(QLabel("启用双重验证:"))
        layout.addWidget(QPushButton("设置双重验证"))
        container.setLayout(layout)
        return container

    def create_data_management(self):
        container = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("数据管理", alignment=Qt.AlignHCenter))
        layout.addWidget(QPushButton("管理药材数据"))
        layout.addWidget(QPushButton("数据备份与恢复"))
        container.setLayout(layout)
        return container

    def create_apps_and_devices(self):
        container = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("应用与设备设置", alignment=Qt.AlignHCenter))
        layout.addWidget(QPushButton("设备管理"))
        layout.addWidget(QPushButton("API管理"))
        layout.addWidget(QPushButton("插件管理"))
        container.setLayout(layout)
        return container

    def create_help_and_support(self):
        container = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("帮助与支持", alignment=Qt.AlignHCenter))
        layout.addWidget(QPushButton("常见问题"))
        layout.addWidget(QPushButton("反馈与建议"))
        layout.addWidget(QPushButton("联系客服"))
        layout.addWidget(QPushButton("使用指南"))
        container.setLayout(layout)
        return container

    def show_account_settings(self):
        self.content_area.setCurrentIndex(0)

    def show_preferences(self):
        self.content_area.setCurrentIndex(1)

    def show_security(self):
        self.content_area.setCurrentIndex(2)

    def show_data_management(self):
        self.content_area.setCurrentIndex(3)

    def show_apps_and_devices(self):
        self.content_area.setCurrentIndex(4)

    def show_help_and_support(self):
        self.content_area.setCurrentIndex(5)

    def upload_avatar(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "选择头像图片", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            try:
                pixmap = QPixmap(file_path).scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            except:
                pixmap = QPixmap().fromImage(QImage())
            avatar_image = self.content_area.widget(0).findChild(QLabel, "avatar_image")
            if avatar_image:
                avatar_image.setPixmap(pixmap)
                QMessageBox.information(self, "上传成功", "头像已成功上传！")
        else:
            QMessageBox.warning(self, "上传失败", "未选择任何图片")

class DashboardPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.initUI()

    def initUI(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 创建内容区域的背景容器
        self.content_widget = QWidget()
        self.content_widget.setStyleSheet("background: transparent;")
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(40, 20, 40, 20)
        content_layout.setSpacing(15)

        # 创建卡片样式函数
        def create_card(title, widget):
            frame = QFrame()
            frame.setStyleSheet("""
                QFrame {
                    background: rgba(255, 255, 255, 0.85);
                    border-radius: 10px;
                    padding: 15px;
                    border: 1px solid #B6D3C5;
                }
            """)
            layout = QVBoxLayout()
            title_label = QLabel(f"🌿 {title}")
            title_label.setStyleSheet("font-size: 18px; color: #2A5D67;")
            layout.addWidget(title_label)
            layout.addWidget(widget)
            frame.setLayout(layout)
            return frame

        # 常用药材库
        self.frequent_herbs = QListWidget()
        self.frequent_herbs.addItems(["当归", "黄芪", "人参", "枸杞", "甘草"])
        self.frequent_herbs.setStyleSheet("""
            QListWidget {
                background: white;
                border: 1px solid #B6D3C5;
                border-radius: 10px;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #E0F0E9;
                font-size: 14px;
                color: #2A5D67;
            }
        """)

        # 今日药典推荐
        self.popular_herbs = QListWidget()
        self.popular_herbs.addItems(["金银花", "菊花", "茯苓", "白术", "熟地黄"])
        self.popular_herbs.setStyleSheet(self.frequent_herbs.styleSheet())

        # 今日推荐
        self.recommended_diets = [
            "杏仁奶（适合春季润燥）\n 材料：甜杏仁20克，大米50克，冰糖适量。\n 用法：杏仁用温水泡软去皮，加水煮沸后改小火熬煮。",
            "绿豆汤（适合夏季消暑）\n 材料：绿豆100克，冰糖适量。\n 用法：绿豆洗净，加水适量，煮至豆烂，加冰糖。"
        ]
        self.daily_recommendations = QListWidget()
        self.daily_recommendations.addItems(self.recommended_diets)
        self.daily_recommendations.setStyleSheet(self.frequent_herbs.styleSheet())

        # 增加推荐部分的高度
        self.daily_recommendations.setMinimumHeight(200)

        content_layout.addWidget(QLabel("中医药智慧云平台", alignment=Qt.AlignCenter))
        content_layout.addWidget(create_card("常用药材库", self.frequent_herbs))
        content_layout.addWidget(create_card("今日药典推荐", self.popular_herbs))
        content_layout.addWidget(create_card("今日推荐", self.daily_recommendations))
        content_layout.addStretch()

        self.content_widget.setLayout(content_layout)

        # 背景图片
        self.bg_label = QLabel(self)
        try:
            self.bg_label.setPixmap(QPixmap("img.png").scaled(
                1280, 720, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation))
        except:
            self.bg_label.setPixmap(QPixmap().fromImage(QImage()))
        self.bg_label.setAlignment(Qt.AlignCenter)
        self.bg_label.lower()

        # 创建滚动区域
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.content_widget)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                margin: 0;
                padding: 0;
                border: none;
            }
        """)

        main_layout.addWidget(self.bg_label)
        main_layout.addWidget(self.scroll_area)

        # 功能标签页
        self.function_tabs = QTabWidget()
        self.function_tabs.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background: rgba(255,255,255,0.8);
                border-radius: 10px;
            }
            QTabBar::tab {
                background: #F0F8FF;
                color: #2A5D67;
                padding: 12px 20px;
                border-radius: 10px;
                margin-right: 5px;
                font-size: 14px;
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background: #E0F0E9;
                color: #1E484E;
                border: 2px solid #4CAF50;
            }
        """)

        # 创建功能标签页
        def create_tab(title, callback):
            tab = QWidget()
            layout = QVBoxLayout()
            layout.setAlignment(Qt.AlignCenter)
            btn = QPushButton(title)
            btn.clicked.connect(callback)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #2A5D67;
                    color: white;
                    border: none;
                    border-radius: 4px;
                    padding: 10px 20px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #1E484E;
                }
            """)
            layout.addWidget(btn)
            tab.setLayout(layout)
            return tab

        # 添加标签页
        self.function_tabs.addTab(create_tab("🔍 药材检索", self.go_to_search_page), "🔍 药材检索")
        self.function_tabs.addTab(create_tab("📷 图像识别", self.go_to_image_recognition_page), "📷 图像识别")
        self.function_tabs.addTab(create_tab("📚 知识学习", self.dummy_function), "📚 知识学习")
        self.function_tabs.addTab(create_tab("⚠️ 今日推荐", self.go_to_recommendations), "⚠️ 今日推荐")
        self.function_tabs.addTab(create_tab("⚙️ 系统设置", self.go_to_settings_page), "⚙️ 系统设置")

        # 退出登录按钮
        logout_btn = QPushButton("退出登录")
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #D32F2F;
                color: white;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 14px;
                margin-top: 20px;
            }
            QPushButton:hover {
                background-color: #F44336;
            }
        """)
        logout_btn.clicked.connect(self.logout)

        # 侧边栏布局
        side_layout = QVBoxLayout()
        side_layout.addWidget(self.function_tabs)
        side_layout.addWidget(logout_btn)

        main_layout.addLayout(side_layout, 1)
        self.setLayout(main_layout)

    def dummy_function(self):
        pass  # 占位，什么也不做

    def resizeEvent(self, event):
        try:
            self.bg_label.setPixmap(QPixmap("img.png").scaled(
                self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation))
        except:
            pass
        super().resizeEvent(event)

    def go_to_settings_page(self):
        self.stacked_widget.setCurrentIndex(5)

    def logout(self):
        self.stacked_widget.setCurrentIndex(0)

    def go_to_search_page(self):
        self.stacked_widget.setCurrentIndex(3)

    def go_to_image_recognition_page(self):
        self.stacked_widget.setCurrentIndex(4)

    def go_to_recommendations(self):
        pass

def adjust_window_size(stack, index):
    if index == 2:
        stack.resize(1280, 820)
    elif index == 1:
        stack.resize(600, 600)
    elif index == 3:
        stack.resize(800, 600)

if __name__ == '__main__':
    QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE_SHEET)

    stack = QStackedWidget()
    stack.setWindowTitle("中医药智慧系统")
    stack.resize(600, 600)
    stack.setMinimumSize(600, 600)
    stack.currentChanged.connect(lambda index: adjust_window_size(stack, index))

    pages = (
        LoginPage(stack),
        RegisterPage(stack),
        DashboardPage(stack),
        HerbSearchPage(stack),
        ImageRecognitionPage(stack),
        SettingsPage(stack)
    )
    for page in pages:
        stack.addWidget(page)

    stack.show()
    sys.exit(app.exec_())
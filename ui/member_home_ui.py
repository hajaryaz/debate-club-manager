
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QListWidget, QListWidgetItem, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QStatusBar,
    QTabWidget, QTextEdit, QVBoxLayout, QWidget)
# ui/member_home_ui.py

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QListWidget, QTextEdit, QTabWidget
)
class Ui_MemberHome(object):
    def setupUi(self, MemberHome):
        if not MemberHome.objectName():
            MemberHome.setObjectName(u"MemberHome")
        MemberHome.resize(800, 600)
        self.centralwidget = QWidget(MemberHome)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_events = QWidget()
        self.tab_events.setObjectName(u"tab_events")
        self.verticalLayout_2 = QVBoxLayout(self.tab_events)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.events_list = QListWidget(self.tab_events)
        self.events_list.setObjectName(u"events_list")

        self.verticalLayout_2.addWidget(self.events_list)

        self.tabWidget.addTab(self.tab_events, "")
        self.tab_announcements = QWidget()
        self.tab_announcements.setObjectName(u"tab_announcements")
        self.verticalLayout_3 = QVBoxLayout(self.tab_announcements)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.announcements_text = QTextEdit(self.tab_announcements)
        self.announcements_text.setObjectName(u"announcements_text")
        self.announcements_text.setReadOnly(True)

        self.verticalLayout_3.addWidget(self.announcements_text)

        self.tabWidget.addTab(self.tab_announcements, "")

        self.verticalLayout.addWidget(self.tabWidget)

        MemberHome.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MemberHome)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuProfile = QMenu(self.menubar)
        self.menuProfile.setObjectName(u"menuProfile")
        MemberHome.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MemberHome)
        self.statusbar.setObjectName(u"statusbar")
        MemberHome.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuProfile.menuAction())

        self.retranslateUi(MemberHome)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MemberHome)
    # setupUi

    def retranslateUi(self, MemberHome):
        MemberHome.setWindowTitle(QCoreApplication.translate("MemberHome", u"Member Dashboard", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_events), QCoreApplication.translate("MemberHome", u"My Events", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_announcements), QCoreApplication.translate("MemberHome", u"Announcements", None))
        self.menuProfile.setTitle(QCoreApplication.translate("MemberHome", u"Profile", None))
    # retranslateUi


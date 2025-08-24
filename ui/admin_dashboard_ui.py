from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QTabWidget, QMenuBar, QMenu, QStatusBar
)

class Ui_AdminDashboard(object):
    def setupUi(self, AdminDashboard):
        if not AdminDashboard.objectName():
            AdminDashboard.setObjectName(u"AdminDashboard")
        AdminDashboard.resize(800, 600)
        self.centralwidget = QWidget(AdminDashboard)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_members = QWidget()
        self.tab_members.setObjectName(u"tab_members")
        self.verticalLayout_2 = QVBoxLayout(self.tab_members)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.members_table = QTableWidget(self.tab_members)
        if (self.members_table.columnCount() < 3):
            self.members_table.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.members_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.members_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.members_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.members_table.setObjectName(u"members_table")

        self.verticalLayout_2.addWidget(self.members_table)

        self.add_member_btn = QPushButton(self.tab_members)
        self.add_member_btn.setObjectName(u"add_member_btn")

        self.verticalLayout_2.addWidget(self.add_member_btn)

        self.tabWidget.addTab(self.tab_members, "")
        self.tab_events = QWidget()
        self.tab_events.setObjectName(u"tab_events")
        self.verticalLayout_3 = QVBoxLayout(self.tab_events)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.events_table = QTableWidget(self.tab_events)
        if (self.events_table.columnCount() < 3):
            self.events_table.setColumnCount(3)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.events_table.setHorizontalHeaderItem(0, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.events_table.setHorizontalHeaderItem(1, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.events_table.setHorizontalHeaderItem(2, __qtablewidgetitem5)
        self.events_table.setObjectName(u"events_table")

        self.verticalLayout_3.addWidget(self.events_table)

        self.add_event_btn = QPushButton(self.tab_events)
        self.add_event_btn.setObjectName(u"add_event_btn")

        self.verticalLayout_3.addWidget(self.add_event_btn)

        self.tabWidget.addTab(self.tab_events, "")

        self.verticalLayout.addWidget(self.tabWidget)

        AdminDashboard.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(AdminDashboard)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        AdminDashboard.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(AdminDashboard)
        self.statusbar.setObjectName(u"statusbar")
        AdminDashboard.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())

        self.retranslateUi(AdminDashboard)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(AdminDashboard)
    # setupUi

    def retranslateUi(self, AdminDashboard):
        AdminDashboard.setWindowTitle(QCoreApplication.translate("AdminDashboard", u"Admin Dashboard", None))
        ___qtablewidgetitem = self.members_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("AdminDashboard", u"Name", None));
        ___qtablewidgetitem1 = self.members_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("AdminDashboard", u"Role", None));
        ___qtablewidgetitem2 = self.members_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("AdminDashboard", u"Email", None));
        self.add_member_btn.setText(QCoreApplication.translate("AdminDashboard", u"Add Member", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_members), QCoreApplication.translate("AdminDashboard", u"Members", None))
        ___qtablewidgetitem3 = self.events_table.horizontalHeaderItem(0)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("AdminDashboard", u"Topic", None));
        ___qtablewidgetitem4 = self.events_table.horizontalHeaderItem(1)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("AdminDashboard", u"Date", None));
        ___qtablewidgetitem5 = self.events_table.horizontalHeaderItem(2)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("AdminDashboard", u"Location", None));
        self.add_event_btn.setText(QCoreApplication.translate("AdminDashboard", u"Add Event", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_events), QCoreApplication.translate("AdminDashboard", u"Events", None))
        self.menuFile.setTitle(QCoreApplication.translate("AdminDashboard", u"File", None))
    # retranslateUi


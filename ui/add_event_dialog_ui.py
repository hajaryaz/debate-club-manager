# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'add_event_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.8.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDateEdit, QDialog,
    QDialogButtonBox, QLabel, QLineEdit, QSizePolicy,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_AddEventDialog(object):
    def setupUi(self, AddEventDialog):
        if not AddEventDialog.objectName():
            AddEventDialog.setObjectName(u"AddEventDialog")
        AddEventDialog.resize(400, 300)
        self.verticalLayout = QVBoxLayout(AddEventDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.titre_label = QLabel(AddEventDialog)
        self.titre_label.setObjectName(u"titre_label")

        self.verticalLayout.addWidget(self.titre_label)

        self.titre_input = QLineEdit(AddEventDialog)
        self.titre_input.setObjectName(u"titre_input")

        self.verticalLayout.addWidget(self.titre_input)

        self.date_label = QLabel(AddEventDialog)
        self.date_label.setObjectName(u"date_label")

        self.verticalLayout.addWidget(self.date_label)

        self.date_input = QDateEdit(AddEventDialog)
        self.date_input.setObjectName(u"date_input")

        self.verticalLayout.addWidget(self.date_input)

        self.description_label = QLabel(AddEventDialog)
        self.description_label.setObjectName(u"description_label")

        self.verticalLayout.addWidget(self.description_label)

        self.description_input = QTextEdit(AddEventDialog)
        self.description_input.setObjectName(u"description_input")

        self.verticalLayout.addWidget(self.description_input)

        self.buttonBox = QDialogButtonBox(AddEventDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(AddEventDialog)

        QMetaObject.connectSlotsByName(AddEventDialog)
    # setupUi

    def retranslateUi(self, AddEventDialog):
        AddEventDialog.setWindowTitle(QCoreApplication.translate("AddEventDialog", u"Ajouter un \u00e9v\u00e9nement", None))
        self.titre_label.setText(QCoreApplication.translate("AddEventDialog", u"Titre de l'\u00e9v\u00e9nement :", None))
        self.date_label.setText(QCoreApplication.translate("AddEventDialog", u"Date de l'\u00e9v\u00e9nement :", None))
        self.description_label.setText(QCoreApplication.translate("AddEventDialog", u"Description :", None))
    # retranslateUi


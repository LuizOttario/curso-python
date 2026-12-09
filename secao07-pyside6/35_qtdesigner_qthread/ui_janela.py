# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'janela.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_JanelaPrincipal(object):
    def setupUi(self, JanelaPrincipal):
        if not JanelaPrincipal.objectName():
            JanelaPrincipal.setObjectName(u"JanelaPrincipal")
        JanelaPrincipal.resize(420, 180)
        self.central = QWidget(JanelaPrincipal)
        self.central.setObjectName(u"central")
        self.layoutPrincipal = QVBoxLayout(self.central)
        self.layoutPrincipal.setObjectName(u"layoutPrincipal")
        self.rotulo = QLabel(self.central)
        self.rotulo.setObjectName(u"rotulo")

        self.layoutPrincipal.addWidget(self.rotulo)

        self.campo = QLineEdit(self.central)
        self.campo.setObjectName(u"campo")

        self.layoutPrincipal.addWidget(self.campo)

        self.botao = QPushButton(self.central)
        self.botao.setObjectName(u"botao")

        self.layoutPrincipal.addWidget(self.botao)

        JanelaPrincipal.setCentralWidget(self.central)
#if QT_CONFIG(shortcut)
        self.rotulo.setBuddy(self.campo)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(JanelaPrincipal)

        QMetaObject.connectSlotsByName(JanelaPrincipal)
    # setupUi

    def retranslateUi(self, JanelaPrincipal):
        JanelaPrincipal.setWindowTitle(QCoreApplication.translate("JanelaPrincipal", u"Qt Designer + QThread", None))
        self.rotulo.setText(QCoreApplication.translate("JanelaPrincipal", u"Quantos passos a tarefa deve ter?", None))
        self.campo.setText(QCoreApplication.translate("JanelaPrincipal", u"5", None))
        self.botao.setText(QCoreApplication.translate("JanelaPrincipal", u"Iniciar", None))
    # retranslateUi


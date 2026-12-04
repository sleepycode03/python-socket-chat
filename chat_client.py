# -*- coding: utf-8 -*-

from PyQt4.QtCore import * 
from PyQt4.QtGui import *
from socket import *
from select import *
import sys
from threading import *
from time import sleep

class MainKakao(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self.WINDOW_HEIGHT = 610
        self.WINDOW_WIDTH = 360

        self.setWindowTitle('MiniTalk')
        self.setGeometry(600, 400, self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.statusBar().showMessage('준비 완료')
        self.setMaximumSize(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.setMinimumSize(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8fafc;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QLabel {
                color: #1e293b;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QListWidget {
                background-color: #eef4fa;
                color: #0f172a;
                border-top: 1px solid #cbd5e1;
                border-bottom: 1px solid #cbd5e1;
                border-left: none;
                border-right: none;
                padding: 6px;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QListWidget::item {
                padding: 4px 8px;
            }
            QTextEdit {
                background-color: #ffffff;
                color: #0f172a;
                border: none;
                padding: 8px;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QPushButton {
                background-color: #ffffff;
                color: #334155;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
            }
        """)

#---------------------------------------------------------------------------------
        
        self.HOST = '127.0.0.1'
        self.PORT = 10000
        self.BUFSIZE = 1024
        self.ADDR = (self.HOST, self.PORT)
        self.isNotEnd = True
        self.rawData = None
        self.TalkItem = None
        self.clientSocket = None        


        self.StartImage = QLabel(self)
        self.StartImage.resize(360, 610)
        self.StartImage.move(0, 0)
        self.StartImage.setStyleSheet("background-color: #f8fafc;")
        self.StartImage.hide()

        self.timer = QTimer()
        self.timer.timeout.connect(self.TimeEnd)
        self.timer.setSingleShot(True)
        self.timer.start(100)

        self.BackImage = QLabel(self)
        self.BackImage.resize(312, 480)
        self.BackImage.move(24, 52)
        self.BackImage.setStyleSheet("background-color: #ffffff; border: 1px solid #dbe2ea; border-radius: 16px;")
        self.BackImage.hide()

        self.ChooseBtn = QPushButton('서버 연결', self)
        self.ChooseBtn.move(64, 396)
        self.ChooseBtn.resize(232, 48)
        self.ChooseBtn.setFont(QFont('Malgun Gothic', 12, QFont.Bold))
        self.ChooseBtn.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 10px;")
        self.ChooseBtn.clicked.connect(self.ServerClicked)
        self.ChooseBtn.hide()

        self.MainImage = QLabel(self)
        self.MainImage.resize(160, 160)
        self.MainImage.move(100, 114)
        self.MainImage.setAlignment(Qt.AlignCenter)
        self.MainImage.setStyleSheet("background-color: transparent; border: none;")
        self.MainImage.setPixmap(QPixmap('images/chat_icon.png').scaled(144, 144, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.MainImage.hide()

        self.LobbyTitle = QLabel('MiniTalk', self)
        self.LobbyTitle.resize(240, 40)
        self.LobbyTitle.move(60, 294)
        self.LobbyTitle.setAlignment(Qt.AlignCenter)
        self.LobbyTitle.setFont(QFont('Malgun Gothic', 20, QFont.Bold))
        self.LobbyTitle.setStyleSheet("color: #0f172a; background-color: transparent;")
        self.LobbyTitle.hide()

        self.getText = QTextEdit(self)
        self.getText.resize(292, 92)
        self.getText.move(4, 514)
        self.getText.setFont(QFont('Malgun Gothic', 10))
        self.getText.setStyleSheet("background-color: #ffffff; border: 1px solid #dbe2ea; border-radius: 8px; padding: 6px;")
        self.getText.hide()

        self.TalkList = QListWidget(self)
        self.TalkList.resize(360, 425)
        self.TalkList.move(0, 85)
        self.TalkList.setFont(QFont('Malgun Gothic', 10))
        self.TalkList.itemClicked.connect(self.ItemClicked)
        self.TalkList.hide()

        self.sendMessage = QPushButton('전송', self)
        self.sendMessage.resize(56, 36)
        self.sendMessage.move(300, 514)
        self.sendMessage.setFont(QFont('Malgun Gothic', 9, QFont.Bold))
        self.sendMessage.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 6px;")
        self.sendMessage.clicked.connect(self.sendClicked)
        self.sendMessage.hide()

        self.DeleteBtn = QPushButton('delete', self)
        self.DeleteBtn.resize(56, 24)
        self.DeleteBtn.move(300, 554)
        self.DeleteBtn.setFont(QFont('Malgun Gothic', 8))
        self.DeleteBtn.clicked.connect(self.DeleteMessageBtn)
        self.DeleteBtn.hide()

        self.DeleteAll = QPushButton('del All', self)
        self.DeleteAll.resize(56, 24)
        self.DeleteAll.move(300, 582)
        self.DeleteAll.setFont(QFont('Malgun Gothic', 8))
        self.DeleteAll.clicked.connect(self.DeleteAllClicked)
        self.DeleteAll.hide()

        self.UserLabel = QLabel('C', self)
        self.UserLabel.resize(46, 46)
        self.UserLabel.move(18, 19)
        self.UserLabel.setAlignment(Qt.AlignCenter)
        self.UserLabel.setFont(QFont('Malgun Gothic', 15, QFont.Bold))
        self.UserLabel.setStyleSheet("background-color: #0f766e; color: #ffffff; border-radius: 23px;")
        self.UserLabel.hide()

        self.UserName = QLabel('MiniTalk (Client)', self)
        self.UserName.resize(200, 22)
        self.UserName.move(76, 20)
        self.UserName.setFont(QFont('Malgun Gothic', 11, QFont.Bold))
        self.UserName.hide()

        self.HelpBtn = QPushButton('?', self)
        self.HelpBtn.move(312, 26)
        self.HelpBtn.resize(30, 30)
        self.HelpBtn.setFont(QFont('Malgun Gothic', 11, QFont.Bold))
        self.HelpBtn.setStyleSheet("background-color: #ffffff; color: #475569; border: 1px solid #cbd5e1; border-radius: 15px;")
        self.HelpBtn.clicked.connect(self.Help)
        self.HelpBtn.hide()

        self.UserInfo = QLabel(self)
        self.UserInfo.resize(210, 20)
        self.UserInfo.move(76, 45)
        self.UserInfo.setFont(QFont('Malgun Gothic', 9))
        self.UserInfo.setStyleSheet("color: #64748b;")
        self.UserInfo.hide()


        self.show()

#------------------------------------------------------------------------------

    def TimeEnd(self):
        self.StartImage.hide()

        self.BackImage.show()
        self.ChooseBtn.show()
        self.MainImage.show()
        self.LobbyTitle.show()

    def ServerClicked(self):
        self.BackImage.hide()
        self.MainImage.hide()
        self.LobbyTitle.hide()
        self.ChooseBtn.hide()

        self.getText.show()
        self.TalkList.show()
        self.sendMessage.show()
        self.DeleteBtn.show()
        self.DeleteAll.show()
        self.UserLabel.show()
        self.UserName.show()
        self.HelpBtn.show()
        self.UserInfo.show()

        T = Thread(target = self.MessageServer)
        T.daemon = True
        T.start()

    def sendClicked(self):
        self.rawData = self.getText.toPlainText()
        self.getText.clear()

    def DeleteMessageBtn(self):
        if self.TalkList.isItemSelected(self.TalkItem):
            self.TalkList.takeItem(self.TalkList.selectedIndexes()[0].row())
        self.TalkItem = None
    def DeleteAllClicked(self):
        self.TalkList.clear()

    def MessageServer(self):

        self.TalkList.addItem('서버 입장')
        
        self.clientSocket = socket(AF_INET, SOCK_STREAM)
        try:
            self.clientSocket.connect(self.ADDR)
            self.UserInfo.setText(str(self.ADDR))
            self.TalkList.addItem('연결성공')

        except Exception as e:
            print(e)
            self.TalkList.addItem('{}:{}'.format(self.HOST, self.PORT))
            self.TalkList.addItem('not found server')
            sys.exit()

        SubT = Thread(target = self.serverRecv)
        SubT.daemon = True
        SubT.start()

        while self.isNotEnd:
            self.rawData = None
            while self.rawData == None:
                pass
            self.clientSocket.send(self.rawData.encode('utf-16'))
            self.TalkList.addItem('Me:{}'.format(self.rawData))

   

    def serverRecv(self):
        while self.isNotEnd:
            clientMessage = self.clientSocket.recv(self.BUFSIZE)
            self.TalkList.addItem('서버장:{}'.format(clientMessage.decode('utf-16')))
        self.clientSocket.close()


    def ItemClicked(self, item):
        self.TalkItem = item

    def Help(self):
        QMessageBox.information(self, '도움말', 'send: 사용자가 작성한 메시지를 상대에게 보냅니다.\ndelete: 대화 리스트에서 선택되어있는 메시지를 삭제합니다.\ndel All:대화 기록을 전부 삭제합니다.\nMiniTalk version: 0.0.1')


#------------------------------------------------------------------------------


def main():
    app = QApplication(sys.argv)
    ex = MainKakao()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
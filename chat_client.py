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
        self.setWindowIcon(QIcon('images/KakaoIcon.png'))
        self.statusBar().showMessage('준비 완료')
        self.setMaximumSize(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.setMinimumSize(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)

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
        self.StartImage.setPixmap(QPixmap('images/KakaoMainImage.jpg'))
        self.StartImage.show()

        self.timer = QTimer()
        self.timer.timeout.connect(self.TimeEnd)
        self.timer.setSingleShot(True)
        self.timer.start(1000)

        self.BackImage = QLabel(self)
        self.BackImage.resize(360, 610)
        self.BackImage.move(0, 0)
        self.BackImage.setPixmap(QPixmap('images/BackGround.jpg'))
        self.BackImage.hide()

        self.ChooseBtn = QPushButton('서버 연결', self)
        self.ChooseBtn.move(80, 400)
        self.ChooseBtn.resize(200, 50)
        self.ChooseBtn.setFont(QFont('', 15))
        self.ChooseBtn.clicked.connect(self.ServerClicked)
        self.ChooseBtn.hide()

        self.MainImage = QLabel(self)
        self.MainImage.resize(250, 250)
        self.MainImage.move(55, 100)
        self.MainImage.setPixmap(QPixmap('images/MainCharacter.png'))
        self.MainImage.hide()

        self.getText = QTextEdit(self)
        self.getText.resize(300, 100)
        self.getText.move(0, 510)
        self.getText.setFont(QFont('', 13))
        self.getText.hide()

        self.TalkList = QListWidget(self)
        self.TalkList.resize(360, 425)
        self.TalkList.move(0, 85)
        self.TalkList.setFont(QFont('', 13))
        self.TalkList.itemClicked.connect(self.ItemClicked)
        self.TalkList.hide()

        self.sendMessage = QPushButton(self)
        self.sendMessage.resize(60, 40)
        self.sendMessage.move(300, 510)
        self.sendMessage.setIcon(QIcon(QPixmap('images/send.png')))
        self.sendMessage.setIconSize(QSize(60, 40))
        self.sendMessage.setFont(QFont('', 12))
        self.sendMessage.clicked.connect(self.sendClicked)
        self.sendMessage.hide()

        self.DeleteBtn = QPushButton('delete', self)
        self.DeleteBtn.resize(60, 30)
        self.DeleteBtn.move(300, 550)
        self.DeleteBtn.clicked.connect(self.DeleteMessageBtn)
        self.DeleteBtn.hide()

        self.DeleteAll = QPushButton('del All', self)
        self.DeleteAll.resize(60, 30)
        self.DeleteAll.move(300, 580)
        self.DeleteAll.clicked.connect(self.DeleteAllClicked)
        self.DeleteAll.hide()

        self.UserLabel = QLabel(self)
        self.UserLabel.resize(55, 55)
        self.UserLabel.move(25, 15)
        self.UserLabel.setPixmap(QPixmap('images/ServerImage.png'))
        self.UserLabel.hide()

        self.UserName = QLabel('MiniTalk', self)
        self.UserName.resize(200, 14)
        self.UserName.move(85, 25)
        self.UserName.setFont(QFont('', 13))
        self.UserName.hide()

        self.HelpBtn = QPushButton(self)
        self.HelpBtn.move(320 ,45)
        self.HelpBtn.resize(40, 40)
        self.HelpBtn.setIcon(QIcon(QPixmap('images/help.png')))
        self.HelpBtn.clicked.connect(self.Help)
        self.HelpBtn.setIconSize(QSize(40, 40))
        self.HelpBtn.hide()

        self.UserInfo = QLabel(self)
        self.UserInfo.resize(200, 14)
        self.UserInfo.move(85, 50)
        self.UserInfo.setFont(QFont('', 13))
        self.UserInfo.hide()


        self.show()

#------------------------------------------------------------------------------

    def TimeEnd(self):
        self.StartImage.hide()

        self.BackImage.show()
        self.ChooseBtn.show()
        self.MainImage.show()

    def ServerClicked(self):
        self.BackImage.hide()
        self.MainImage.hide()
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
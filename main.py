try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except: 
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'C:/Users/ICT68/Documents/maya/2025/scripts/myStyleTool'

class MyStyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent =None):
		super().__init__(parent)

		self.setWindowTitle('My Tool')
		self.resize(300,100)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet('background-color: qlineargradient( x1:0 y1:0, x2:1 y2:0, stop: 0 #432DD7 , stop:1 #615FFF );')

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/icon.jpg")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(100,100),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation

		)
		self.imageLabel.setPixmap(scaled_pixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)

		self.mainLayout.addWidget(self.imageLabel)


		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.nameLabel = QtWidgets.QLabel('Name :')
		self.nameLineEdit = QtWidgets.QLineEdit()

		self.nameLayout.addWidget(self.nameLabel)
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('Create')
		self.createButton.setStyleSheet(
			'''
				QPushButton{
					background-color: #FDC745;

					color: black;
					border-radius: 10px;
					font-size : 16px;
					padding: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
				QPushButton:hover{
					background-color: qlineargradient( x1:0 y1:0, x2:1 y2:0, stop: 0 #A684FF , stop:1 #FFA1AD );
				}
				QPushButton:pressed{
					background-color: qlineargradient( x1:0 y1:0, x2:1 y2:0, stop: 0 #FFB86A , stop:1 #F6339A );
				}

			'''
		)

		self.cancelButton = QtWidgets.QPushButton('Cancel')
		self.cancelButton.setStyleSheet(
			'''
				QPushButton{
					background-color: #96F7E4;

					color:black;
					border-radius: 10px;
					font-size : 16px;
					padding: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
				QPushButton:hover{
					background-color: qlineargradient( x1:0 y1:0, x2:1 y2:0, stop: 0 #21BCFF , stop:1 #DAB2FF );
				}
				QPushButton:pressed{
					background-color: qlineargradient( x1:0 y1:0, x2:1 y2:0, stop: 0 #FF6467 , stop:1 #FFB86A );
				}

			'''
		)
		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch()

def run():
	global ui
	try:
		ui.close()
	except:
		pass		

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()),QtWidgets.QWidget)
	ui = MyStyleToolDialog(parent=ptr)
	ui.show()
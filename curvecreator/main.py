from PySide6.QtWidgets import QApplication, QWidget

#import sys
from maya import OpenMayaUI as omui
from shiboken6 import wrapInstance

#from curvecreator.ui.mainWindow import MainWindow
import curvecreator.ui.mainWindow as mainWindow

def get_maya_mainwindow():
    """Returns the Maya main window as a QWidget."""
    ptr = omui.MQtUtil.mainWindow()
    return wrapInstance(int(ptr), QWidget)


def open_window():
    """
    ID Maya and attach tool window.
    """
    print('Opening Template Tool Window NEW')
    # Maya uses this so it should always return True
    if QApplication.instance():
        # Id any current instances of tool and destroy
        for win in (QApplication.allWindows()):
            if 'myToolWindowName' in win.objectName(): # update this name to match name below
                win.destroy()
  
    mayaMainWindow = get_maya_mainwindow()
    window = mainWindow.MainWindow(parent = mayaMainWindow)
    window.setObjectName('myToolWindowName') # code above uses this to ID any existing windows
    window.setWindowTitle('Template Tool')
    window.show()

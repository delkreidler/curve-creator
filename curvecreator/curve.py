import maya.cmds as cmds
import maya.api.OpenMaya as om2

import pprint as pp

class EmptyCurveException(Exception):
    """Raised when no curve is selected."""
    pass

def create_curve():
    print("making curve")

def save_curve():
   print("saving curve") 
   print("getting curve info")
   curve_info()
   print("saving curve info to json")

def curve_info():
    '''Get curve info from Maya and return as a dictionary.'''
    try:
        #use filterExpand to get list of selected curves with sm=9 (nurbsCurve), returns none if no curves selected. Automatically goes through children objects 
        # curve_list = cmds.filterExpand(ex=True, sm=9)
        # if curve_list is None:
        #     print("No curve selected. Please select a curve and try again.")
        #     return None
        # print(f"Selected curves: {curve_list}")

        curve_list = verify_curve_selection()
        if curve_list: #can catch if an empty list.
        # if curve_list != None: #will not catch if an empty list
            #with the curve list go through each curve and get the degree, knots, form, and control points
            curve_data = get_curve_data(curve_list[0])
            pp.pprint(f"Curve data: {curve_data}")

            pp.pprint("creating test curve with curve data")
            curv = cmds.curve(p=curve_data["cvs"], knot=curve_data["knots"], degree=curve_data["degree"], periodic=curve_data["form"])
    except EmptyCurveException as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Error verifying curve selection: {e}")
        return None
    
def get_curve_data(curve):
    '''Get curve data from Maya and return as a dictionary. Uses OpenMaya API for better performance and easier access to curve data.'''
    # Source - https://stackoverflow.com/q/75538766
    # Posted by anotherAmy, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-05-28, License - CC BY-SA 4.0
    try:
        #make a selection list and add the curve to it, then get the dag path of the curve (exact path in maya)
        msel = om2.MSelectionList()
        msel.add(curve)
        curveMob = msel.getDagPath(0)

        #use MFnNurbsCurve to get curve data
        curvFn = om2.MFnNurbsCurve(curveMob)

        #grab the points and put it into a pointArray
        points = om2.MPointArray()
        points = curvFn.cvPositions()
        pointArray = []
        #clean up, convert to list of tuples 
        for point in points:
            pointTuple = (point.x, point.y, point.z)
            pointArray.append(pointTuple)

        #get knots
        knots = om2.MPointArray()
        knots = curvFn.knots()

        #get degree and form
        degree = curvFn.degree

        form= curvFn.form
        if form == 3:
            form = 1
        else:
            form = 0

        #return curve data
        curve_data = {
            "degree": degree,
            "knots": knots,
            "form": form,
            "cvs": pointArray
        }
        return curve_data
    except Exception as e:
        print(f"Error getting curve data: {e}")
        return None

def verify_curve_selection():
    #use filterExpand to get list of selected curves with sm=9 (nurbsCurve), returns none if no curves selected. Automatically goes through children objects 
        curve_list = cmds.filterExpand(ex=True, sm=9)
        if not curve_list:
            print("No curve selected. Please select a curve and try again.")
            cmds.confirmDialog(title="Error", message="No curve selected. Please select a curve and try again.", button=["OK"])
            raise EmptyCurveException("nothing selected")
        else:
            print(f"Selected curves: {curve_list}")
        return curve_list

def test():
    pass


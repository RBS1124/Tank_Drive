from vex import *
import math

brain = Brain()
controller = Controller()
wait(0.5, SECONDS)

left_mbottom = Motor(Ports.PORT9, GearSetting.RATIO_18_1, False)
left_mtop = Motor(Ports.PORT8, GearSetting.RATIO_18_1, False)
left_side = MotorGroup(left_mbottom, left_mtop)

right_mbottom = Motor(Ports.PORT3, GearSetting.RATIO_18_1, True)
right_mtop = Motor(Ports.PORT4, GearSetting.RATIO_18_1, True)
right_side = MotorGroup(right_mbottom, right_mtop)

drivetrain = MotorGroup(right_side,left_side)

# right and left are from looking at the back of the robot
clawmove_left = Motor(Ports.PORT1, GearSetting.RATIO_36_1, True)
clawmove_right = Motor(Ports.PORT2, GearSetting.RATIO_36_1, False)
clawmove = MotorGroup(clawmove_left, clawmove_right)

clawclamp = Motor(Ports.PORT10, GearSetting.RATIO_36_1, True)

def claw_open():
    clawclamp.spin(REVERSE,75,PERCENT)
    wait(500,MSEC)
    clawclamp.stop(HOLD)

def claw_close():
    clawclamp.spin(FORWARD,75,PERCENT)
    wait(500,MSEC)
    clawclamp.stop(HOLD)

def PID():
    



def autonomous():
    # Set hold settings and base speeds
    left_side.set_stopping(HOLD)
    right_side.set_stopping(HOLD)
    
    left_side.set_velocity(25, PERCENT)
    right_side.set_velocity(25, PERCENT)
    clawclamp.set_velocity(25, PERCENT)
    clawmove.set_velocity(100, PERCENT)

   
    claw_close()
    clawmove.spin_for(FORWARD,80,DEGREES,25,PERCENT)


    # Move forward/turn
    left_side.spin_for(REVERSE, 360, DEGREES, 20, PERCENT, wait=False) 
    right_side.spin_for(REVERSE, 360, DEGREES, 20, PERCENT, wait=True) 

    left_side.spin_for(REVERSE, 200, DEGREES, 20, PERCENT, wait=False) 
    right_side.spin_for(FORWARD, 200, DEGREES, 20, PERCENT, wait=True) 

    left_side.spin_for(REVERSE, 350, DEGREES, 20, PERCENT, wait=False) 
    right_side.spin_for(REVERSE, 350, DEGREES, 20, PERCENT, wait=True) 


    clawmove.spin_for(REVERSE,25,DEGREES,20,PERCENT, wait=True)
    claw_open()

    clawmove.spin_for(FORWARD,15,DEGREES,50,PERCENT, wait=True)
    claw_close()
    claw_open()
    clawmove.spin_for(FORWARD,75,DEGREES,50,PERCENT)

def driver_control():
    global modifier
    turn_intensity = 0
    left_velocity = 0
    right_velocity = 0
    clawmove_toggle = True
    clawclamp_toggle = True
    modifier = 1
    right_released = False
    left_released = False
    while True:
        left_speed = controller.axis3.position()
        right_speed = controller.axis2.position()

        if controller.buttonL1.pressing():
            modifier = 0.25
        else:
            modifier = 1
        #============================================================================================
        #slowdown code (PID should be for auton):
        # Left side drive
        if abs(left_speed) > 5:
            left_side.spin(FORWARD, -left_speed * modifier, PERCENT)
            left_released = False
        else:
            if not left_released:
                left_released = True
                left_velocity = left_side.velocity(RPM)
            left_velocity = left_velocity * .76
            if abs(left_velocity) > 3:
                left_side.spin(FORWARD, left_velocity, RPM)
            else:
                left_side.stop()

        # Right side drive
        if abs(right_speed) > 5:
            right_side.spin(FORWARD, -right_speed * modifier, PERCENT)
            right_released = False
        else:
            if not right_released:
                right_released = True
                right_velocity = right_side.velocity(RPM)
            right_velocity = right_velocity * .76
            if abs(right_velocity) > 3:
                right_side.spin(FORWARD, right_velocity, RPM)
            else:
                right_side.stop()
        
        #================================================================================================
        

        # Claw clamping mechanic
        if controller.buttonA.pressing():
            if clawclamp_toggle == True:
                clawclamp.spin(FORWARD, 50, PERCENT)
                wait(500, MSEC)
                clawclamp.stop()
                clawclamp_toggle = False
                while controller.buttonA.pressing():
                    wait(5, MSEC)
            elif clawclamp_toggle == False:
                clawclamp.spin(REVERSE, 50, PERCENT)
                wait(500, MSEC)
                clawclamp.stop()
                clawclamp_toggle = True
                while controller.buttonA.pressing():
                    wait(5, MSEC)

        # Claw arm movement mechanic
        if controller.buttonR1.pressing():
            clawmove.spin(FORWARD, 20, PERCENT)
        elif controller.buttonR2.pressing():
            clawmove.spin(REVERSE, 20, PERCENT)
        else:
            clawmove.stop(HOLD)
            
        wait(20, MSEC)


comp = Competition(driver_control, autonomous)


        

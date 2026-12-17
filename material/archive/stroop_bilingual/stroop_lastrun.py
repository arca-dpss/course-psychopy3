#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on Wed Dec 16 13:10:18 2026
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

import psychopy.iohub as io
from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'stroop'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '',
    'session': '001',
    'gender (m/f)': '',
    'rep': '8',
    'practice': '3',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1680, 1050]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/PT_%s' % (expInfo['participant'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='/Users/thomasquettier/Library/Mobile Documents/com~apple~CloudDocs/01.WORK/03.RESOURCES/01.GITHUB/Arcapy/material/archive/stroop_bilingual/stroop_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('debug')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=True, allowStencil=False,
            monitor='testMonitor', color=[-1,-1,-1], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [-1,-1,-1]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    
    # Setup iohub keyboard
    ioConfig['Keyboard'] = dict(use_keymap='psychopy')
    
    # Setup iohub experiment
    ioConfig['Experiment'] = dict(filename=thisExp.dataFileName)
    
    # Start ioHub server
    ioServer = io.launchHubServer(window=win, **ioConfig)
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='iohub'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='ioHub',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ioHub'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "CONTROBILANCIAMENTO" ---
    
    # --- Initialize components for Routine "ISTR_PRACTICE" ---
    istr_practice_txt = visual.TextStim(win=win, name='istr_practice_txt',
        text="Please press;\nLeft for red LETTERS\nDown for green LETTERS\nRight for blue LETTERS\n(Esc will quit)\n\nLet's start with a few practice trials\n\nPress any key to continue",
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    istr_practice_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "PRACTICE_TRIAL" ---
    practice_trial_txt = visual.TextStim(win=win, name='practice_trial_txt',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    practice_trial_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "FEEDBACK" ---
    feedback_txt = visual.TextStim(win=win, name='feedback_txt',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "ISTR_EXP" ---
    istr_exp_txt = visual.TextStim(win=win, name='istr_exp_txt',
        text='\n\nRemember, ignore the word itself; press:\nLeft for red LETTERS\nDown for green LETTERS\nRight for blue LETTERS\n\n\nPress “space” to continue',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    istr_exp_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "ENG_TRIAL" ---
    eng_trial_txt = visual.TextStim(win=win, name='eng_trial_txt',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    eng_trial_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "ITI" ---
    iti_txt = visual.TextStim(win=win, name='iti_txt',
        text=None,
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "ITA_TRIAL" ---
    ita_trial_txt = visual.TextStim(win=win, name='ita_trial_txt',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    ita_trial_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "ITI" ---
    iti_txt = visual.TextStim(win=win, name='iti_txt',
        text=None,
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "BREAK" ---
    break_txt = visual.TextStim(win=win, name='break_txt',
        text='Pausa\n\nPremi “space” per continuare',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    break_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # --- Initialize components for Routine "SWITCH" ---
    
    # --- Initialize components for Routine "THANKS" ---
    thanks_txt = visual.TextStim(win=win, name='thanks_txt',
        text='This is the end of the experiment.\n\nThanks!',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    thanks_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='ioHub')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "CONTROBILANCIAMENTO" ---
    # create an object to store info about Routine CONTROBILANCIAMENTO
    CONTROBILANCIAMENTO = data.Routine(
        name='CONTROBILANCIAMENTO',
        components=[],
    )
    CONTROBILANCIAMENTO.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code
    nreppractice = int(expInfo["practice"])
    
    nrepBreak = 1
    
    num = int(expInfo["participant"])
    
    if (num % 2) == 0:
        nrepENG = 0
        nrepITA = expInfo['rep']
    else:
         nrepENG = expInfo['rep']
         nrepITA = 0
    
    
    # store start times for CONTROBILANCIAMENTO
    CONTROBILANCIAMENTO.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    CONTROBILANCIAMENTO.tStart = globalClock.getTime(format='float')
    CONTROBILANCIAMENTO.status = STARTED
    thisExp.addData('CONTROBILANCIAMENTO.started', CONTROBILANCIAMENTO.tStart)
    CONTROBILANCIAMENTO.maxDuration = None
    # keep track of which components have finished
    CONTROBILANCIAMENTOComponents = CONTROBILANCIAMENTO.components
    for thisComponent in CONTROBILANCIAMENTO.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "CONTROBILANCIAMENTO" ---
    thisExp.currentRoutine = CONTROBILANCIAMENTO
    CONTROBILANCIAMENTO.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=CONTROBILANCIAMENTO,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            CONTROBILANCIAMENTO.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if CONTROBILANCIAMENTO.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in CONTROBILANCIAMENTO.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "CONTROBILANCIAMENTO" ---
    for thisComponent in CONTROBILANCIAMENTO.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for CONTROBILANCIAMENTO
    CONTROBILANCIAMENTO.tStop = globalClock.getTime(format='float')
    CONTROBILANCIAMENTO.tStopRefresh = tThisFlipGlobal
    thisExp.addData('CONTROBILANCIAMENTO.stopped', CONTROBILANCIAMENTO.tStop)
    thisExp.nextEntry()
    # the Routine "CONTROBILANCIAMENTO" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "ISTR_PRACTICE" ---
    # create an object to store info about Routine ISTR_PRACTICE
    ISTR_PRACTICE = data.Routine(
        name='ISTR_PRACTICE',
        components=[istr_practice_txt, istr_practice_kb],
    )
    ISTR_PRACTICE.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for istr_practice_kb
    istr_practice_kb.keys = []
    istr_practice_kb.rt = []
    _istr_practice_kb_allKeys = []
    # store start times for ISTR_PRACTICE
    ISTR_PRACTICE.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    ISTR_PRACTICE.tStart = globalClock.getTime(format='float')
    ISTR_PRACTICE.status = STARTED
    thisExp.addData('ISTR_PRACTICE.started', ISTR_PRACTICE.tStart)
    ISTR_PRACTICE.maxDuration = None
    # keep track of which components have finished
    ISTR_PRACTICEComponents = ISTR_PRACTICE.components
    for thisComponent in ISTR_PRACTICE.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "ISTR_PRACTICE" ---
    thisExp.currentRoutine = ISTR_PRACTICE
    ISTR_PRACTICE.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *istr_practice_txt* updates
        
        # if istr_practice_txt is starting this frame...
        if istr_practice_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            istr_practice_txt.frameNStart = frameN  # exact frame index
            istr_practice_txt.tStart = t  # local t and not account for scr refresh
            istr_practice_txt.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(istr_practice_txt, 'tStartRefresh')  # time at next scr refresh
            # update status
            istr_practice_txt.status = STARTED
            istr_practice_txt.setAutoDraw(True)
        
        # if istr_practice_txt is active this frame...
        if istr_practice_txt.status == STARTED:
            # update params
            pass
        
        # *istr_practice_kb* updates
        waitOnFlip = False
        
        # if istr_practice_kb is starting this frame...
        if istr_practice_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            istr_practice_kb.frameNStart = frameN  # exact frame index
            istr_practice_kb.tStart = t  # local t and not account for scr refresh
            istr_practice_kb.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(istr_practice_kb, 'tStartRefresh')  # time at next scr refresh
            # update status
            istr_practice_kb.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(istr_practice_kb.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(istr_practice_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if istr_practice_kb.status == STARTED and not waitOnFlip:
            theseKeys = istr_practice_kb.getKeys(keyList=["space"], ignoreKeys=["escape"], waitRelease=False)
            _istr_practice_kb_allKeys.extend(theseKeys)
            if len(_istr_practice_kb_allKeys):
                istr_practice_kb.keys = _istr_practice_kb_allKeys[-1].name  # just the last key pressed
                istr_practice_kb.rt = _istr_practice_kb_allKeys[-1].rt
                istr_practice_kb.duration = _istr_practice_kb_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=ISTR_PRACTICE,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            ISTR_PRACTICE.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if ISTR_PRACTICE.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in ISTR_PRACTICE.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "ISTR_PRACTICE" ---
    for thisComponent in ISTR_PRACTICE.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for ISTR_PRACTICE
    ISTR_PRACTICE.tStop = globalClock.getTime(format='float')
    ISTR_PRACTICE.tStopRefresh = tThisFlipGlobal
    thisExp.addData('ISTR_PRACTICE.stopped', ISTR_PRACTICE.tStop)
    thisExp.nextEntry()
    # the Routine "ISTR_PRACTICE" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Loop_practice = data.TrialHandler2(
        name='Loop_practice',
        nReps=nreppractice, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('conditions.xlsx'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(Loop_practice)  # add the loop to the experiment
    thisLoop_practice = Loop_practice.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisLoop_practice.rgb)
    if thisLoop_practice != None:
        for paramName in thisLoop_practice:
            globals()[paramName] = thisLoop_practice[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisLoop_practice in Loop_practice:
        Loop_practice.status = STARTED
        if hasattr(thisLoop_practice, 'status'):
            thisLoop_practice.status = STARTED
        currentLoop = Loop_practice
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisLoop_practice.rgb)
        if thisLoop_practice != None:
            for paramName in thisLoop_practice:
                globals()[paramName] = thisLoop_practice[paramName]
        
        # --- Prepare to start Routine "PRACTICE_TRIAL" ---
        # create an object to store info about Routine PRACTICE_TRIAL
        PRACTICE_TRIAL = data.Routine(
            name='PRACTICE_TRIAL',
            components=[practice_trial_txt, practice_trial_kb],
        )
        PRACTICE_TRIAL.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        practice_trial_txt.setColor(letterColor, colorSpace='rgb')
        practice_trial_txt.setText(parola)
        # create starting attributes for practice_trial_kb
        practice_trial_kb.keys = []
        practice_trial_kb.rt = []
        _practice_trial_kb_allKeys = []
        # store start times for PRACTICE_TRIAL
        PRACTICE_TRIAL.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        PRACTICE_TRIAL.tStart = globalClock.getTime(format='float')
        PRACTICE_TRIAL.status = STARTED
        thisExp.addData('PRACTICE_TRIAL.started', PRACTICE_TRIAL.tStart)
        PRACTICE_TRIAL.maxDuration = None
        # keep track of which components have finished
        PRACTICE_TRIALComponents = PRACTICE_TRIAL.components
        for thisComponent in PRACTICE_TRIAL.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "PRACTICE_TRIAL" ---
        thisExp.currentRoutine = PRACTICE_TRIAL
        PRACTICE_TRIAL.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisLoop_practice, 'status') and thisLoop_practice.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *practice_trial_txt* updates
            
            # if practice_trial_txt is starting this frame...
            if practice_trial_txt.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                practice_trial_txt.frameNStart = frameN  # exact frame index
                practice_trial_txt.tStart = t  # local t and not account for scr refresh
                practice_trial_txt.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practice_trial_txt, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practice_trial_txt.started')
                # update status
                practice_trial_txt.status = STARTED
                practice_trial_txt.setAutoDraw(True)
            
            # if practice_trial_txt is active this frame...
            if practice_trial_txt.status == STARTED:
                # update params
                pass
            
            # *practice_trial_kb* updates
            waitOnFlip = False
            
            # if practice_trial_kb is starting this frame...
            if practice_trial_kb.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                practice_trial_kb.frameNStart = frameN  # exact frame index
                practice_trial_kb.tStart = t  # local t and not account for scr refresh
                practice_trial_kb.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practice_trial_kb, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practice_trial_kb.started')
                # update status
                practice_trial_kb.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(practice_trial_kb.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(practice_trial_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if practice_trial_kb.status == STARTED and not waitOnFlip:
                theseKeys = practice_trial_kb.getKeys(keyList=['left','right','down'], ignoreKeys=["escape"], waitRelease=False)
                _practice_trial_kb_allKeys.extend(theseKeys)
                if len(_practice_trial_kb_allKeys):
                    practice_trial_kb.keys = _practice_trial_kb_allKeys[0].name  # just the first key pressed
                    practice_trial_kb.rt = _practice_trial_kb_allKeys[0].rt
                    practice_trial_kb.duration = _practice_trial_kb_allKeys[0].duration
                    # was this correct?
                    if (practice_trial_kb.keys == str(corrAns)) or (practice_trial_kb.keys == corrAns):
                        practice_trial_kb.corr = 1
                    else:
                        practice_trial_kb.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=PRACTICE_TRIAL,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                PRACTICE_TRIAL.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if PRACTICE_TRIAL.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in PRACTICE_TRIAL.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "PRACTICE_TRIAL" ---
        for thisComponent in PRACTICE_TRIAL.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for PRACTICE_TRIAL
        PRACTICE_TRIAL.tStop = globalClock.getTime(format='float')
        PRACTICE_TRIAL.tStopRefresh = tThisFlipGlobal
        thisExp.addData('PRACTICE_TRIAL.stopped', PRACTICE_TRIAL.tStop)
        # check responses
        if practice_trial_kb.keys in ['', [], None]:  # No response was made
            practice_trial_kb.keys = None
            # was no response the correct answer?!
            if str(corrAns).lower() == 'none':
               practice_trial_kb.corr = 1;  # correct non-response
            else:
               practice_trial_kb.corr = 0;  # failed to respond (incorrectly)
        # store data for Loop_practice (TrialHandler)
        Loop_practice.addData('practice_trial_kb.keys',practice_trial_kb.keys)
        Loop_practice.addData('practice_trial_kb.corr', practice_trial_kb.corr)
        if practice_trial_kb.keys != None:  # we had a response
            Loop_practice.addData('practice_trial_kb.rt', practice_trial_kb.rt)
            Loop_practice.addData('practice_trial_kb.duration', practice_trial_kb.duration)
        # the Routine "PRACTICE_TRIAL" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "FEEDBACK" ---
        # create an object to store info about Routine FEEDBACK
        FEEDBACK = data.Routine(
            name='FEEDBACK',
            components=[feedback_txt],
        )
        FEEDBACK.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from feedback_code
        if practice_trial_kb.corr:
            msg = "Correct! RT={:.3f}".format(practice_trial_kb.rt)
        else:
            msg = "Oops! That was wrong"
        feedback_txt.setText(msg)
        # store start times for FEEDBACK
        FEEDBACK.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        FEEDBACK.tStart = globalClock.getTime(format='float')
        FEEDBACK.status = STARTED
        thisExp.addData('FEEDBACK.started', FEEDBACK.tStart)
        FEEDBACK.maxDuration = None
        # keep track of which components have finished
        FEEDBACKComponents = FEEDBACK.components
        for thisComponent in FEEDBACK.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "FEEDBACK" ---
        thisExp.currentRoutine = FEEDBACK
        FEEDBACK.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisLoop_practice, 'status') and thisLoop_practice.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *feedback_txt* updates
            
            # if feedback_txt is starting this frame...
            if feedback_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                feedback_txt.frameNStart = frameN  # exact frame index
                feedback_txt.tStart = t  # local t and not account for scr refresh
                feedback_txt.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(feedback_txt, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'feedback_txt.started')
                # update status
                feedback_txt.status = STARTED
                feedback_txt.setAutoDraw(True)
            
            # if feedback_txt is active this frame...
            if feedback_txt.status == STARTED:
                # update params
                pass
            
            # if feedback_txt is stopping this frame...
            if feedback_txt.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > feedback_txt.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    feedback_txt.tStop = t  # not accounting for scr refresh
                    feedback_txt.tStopRefresh = tThisFlipGlobal  # on global time
                    feedback_txt.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'feedback_txt.stopped')
                    # update status
                    feedback_txt.status = FINISHED
                    feedback_txt.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=FEEDBACK,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                FEEDBACK.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if FEEDBACK.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in FEEDBACK.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "FEEDBACK" ---
        for thisComponent in FEEDBACK.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for FEEDBACK
        FEEDBACK.tStop = globalClock.getTime(format='float')
        FEEDBACK.tStopRefresh = tThisFlipGlobal
        thisExp.addData('FEEDBACK.stopped', FEEDBACK.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if FEEDBACK.maxDurationReached:
            routineTimer.addTime(-FEEDBACK.maxDuration)
        elif FEEDBACK.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisLoop_practice as finished
        if hasattr(thisLoop_practice, 'status'):
            thisLoop_practice.status = FINISHED
        # if awaiting a pause, pause now
        if Loop_practice.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Loop_practice.status = STARTED
        thisExp.nextEntry()
        
    # completed nreppractice repeats of 'Loop_practice'
    Loop_practice.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "ISTR_EXP" ---
    # create an object to store info about Routine ISTR_EXP
    ISTR_EXP = data.Routine(
        name='ISTR_EXP',
        components=[istr_exp_txt, istr_exp_kb],
    )
    ISTR_EXP.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for istr_exp_kb
    istr_exp_kb.keys = []
    istr_exp_kb.rt = []
    _istr_exp_kb_allKeys = []
    # store start times for ISTR_EXP
    ISTR_EXP.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    ISTR_EXP.tStart = globalClock.getTime(format='float')
    ISTR_EXP.status = STARTED
    thisExp.addData('ISTR_EXP.started', ISTR_EXP.tStart)
    ISTR_EXP.maxDuration = None
    # keep track of which components have finished
    ISTR_EXPComponents = ISTR_EXP.components
    for thisComponent in ISTR_EXP.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "ISTR_EXP" ---
    thisExp.currentRoutine = ISTR_EXP
    ISTR_EXP.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *istr_exp_txt* updates
        
        # if istr_exp_txt is starting this frame...
        if istr_exp_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            istr_exp_txt.frameNStart = frameN  # exact frame index
            istr_exp_txt.tStart = t  # local t and not account for scr refresh
            istr_exp_txt.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(istr_exp_txt, 'tStartRefresh')  # time at next scr refresh
            # update status
            istr_exp_txt.status = STARTED
            istr_exp_txt.setAutoDraw(True)
        
        # if istr_exp_txt is active this frame...
        if istr_exp_txt.status == STARTED:
            # update params
            pass
        
        # *istr_exp_kb* updates
        waitOnFlip = False
        
        # if istr_exp_kb is starting this frame...
        if istr_exp_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            istr_exp_kb.frameNStart = frameN  # exact frame index
            istr_exp_kb.tStart = t  # local t and not account for scr refresh
            istr_exp_kb.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(istr_exp_kb, 'tStartRefresh')  # time at next scr refresh
            # update status
            istr_exp_kb.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(istr_exp_kb.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(istr_exp_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if istr_exp_kb.status == STARTED and not waitOnFlip:
            theseKeys = istr_exp_kb.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _istr_exp_kb_allKeys.extend(theseKeys)
            if len(_istr_exp_kb_allKeys):
                istr_exp_kb.keys = _istr_exp_kb_allKeys[-1].name  # just the last key pressed
                istr_exp_kb.rt = _istr_exp_kb_allKeys[-1].rt
                istr_exp_kb.duration = _istr_exp_kb_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=ISTR_EXP,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            ISTR_EXP.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if ISTR_EXP.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in ISTR_EXP.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "ISTR_EXP" ---
    for thisComponent in ISTR_EXP.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for ISTR_EXP
    ISTR_EXP.tStop = globalClock.getTime(format='float')
    ISTR_EXP.tStopRefresh = tThisFlipGlobal
    thisExp.addData('ISTR_EXP.stopped', ISTR_EXP.tStop)
    thisExp.nextEntry()
    # the Routine "ISTR_EXP" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Loop_controbilanciamento = data.TrialHandler2(
        name='Loop_controbilanciamento',
        nReps=2.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=False, 
    )
    thisExp.addLoop(Loop_controbilanciamento)  # add the loop to the experiment
    thisLoop_controbilanciamento = Loop_controbilanciamento.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisLoop_controbilanciamento.rgb)
    if thisLoop_controbilanciamento != None:
        for paramName in thisLoop_controbilanciamento:
            globals()[paramName] = thisLoop_controbilanciamento[paramName]
    
    for thisLoop_controbilanciamento in Loop_controbilanciamento:
        Loop_controbilanciamento.status = STARTED
        if hasattr(thisLoop_controbilanciamento, 'status'):
            thisLoop_controbilanciamento.status = STARTED
        currentLoop = Loop_controbilanciamento
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisLoop_controbilanciamento.rgb)
        if thisLoop_controbilanciamento != None:
            for paramName in thisLoop_controbilanciamento:
                globals()[paramName] = thisLoop_controbilanciamento[paramName]
        
        # set up handler to look after randomisation of conditions etc
        Loop_Eng = data.TrialHandler2(
            name='Loop_Eng',
            nReps=nrepENG, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('conditions.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(Loop_Eng)  # add the loop to the experiment
        thisLoop_Eng = Loop_Eng.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisLoop_Eng.rgb)
        if thisLoop_Eng != None:
            for paramName in thisLoop_Eng:
                globals()[paramName] = thisLoop_Eng[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisLoop_Eng in Loop_Eng:
            Loop_Eng.status = STARTED
            if hasattr(thisLoop_Eng, 'status'):
                thisLoop_Eng.status = STARTED
            currentLoop = Loop_Eng
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisLoop_Eng.rgb)
            if thisLoop_Eng != None:
                for paramName in thisLoop_Eng:
                    globals()[paramName] = thisLoop_Eng[paramName]
            
            # --- Prepare to start Routine "ENG_TRIAL" ---
            # create an object to store info about Routine ENG_TRIAL
            ENG_TRIAL = data.Routine(
                name='ENG_TRIAL',
                components=[eng_trial_txt, eng_trial_kb],
            )
            ENG_TRIAL.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            eng_trial_txt.setColor(letterColor, colorSpace='rgb')
            eng_trial_txt.setText(word)
            # create starting attributes for eng_trial_kb
            eng_trial_kb.keys = []
            eng_trial_kb.rt = []
            _eng_trial_kb_allKeys = []
            # store start times for ENG_TRIAL
            ENG_TRIAL.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            ENG_TRIAL.tStart = globalClock.getTime(format='float')
            ENG_TRIAL.status = STARTED
            thisExp.addData('ENG_TRIAL.started', ENG_TRIAL.tStart)
            ENG_TRIAL.maxDuration = None
            # keep track of which components have finished
            ENG_TRIALComponents = ENG_TRIAL.components
            for thisComponent in ENG_TRIAL.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "ENG_TRIAL" ---
            thisExp.currentRoutine = ENG_TRIAL
            ENG_TRIAL.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisLoop_Eng, 'status') and thisLoop_Eng.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *eng_trial_txt* updates
                
                # if eng_trial_txt is starting this frame...
                if eng_trial_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    eng_trial_txt.frameNStart = frameN  # exact frame index
                    eng_trial_txt.tStart = t  # local t and not account for scr refresh
                    eng_trial_txt.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(eng_trial_txt, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'eng_trial_txt.started')
                    # update status
                    eng_trial_txt.status = STARTED
                    eng_trial_txt.setAutoDraw(True)
                
                # if eng_trial_txt is active this frame...
                if eng_trial_txt.status == STARTED:
                    # update params
                    pass
                
                # *eng_trial_kb* updates
                waitOnFlip = False
                
                # if eng_trial_kb is starting this frame...
                if eng_trial_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    eng_trial_kb.frameNStart = frameN  # exact frame index
                    eng_trial_kb.tStart = t  # local t and not account for scr refresh
                    eng_trial_kb.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(eng_trial_kb, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'eng_trial_kb.started')
                    # update status
                    eng_trial_kb.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(eng_trial_kb.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(eng_trial_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if eng_trial_kb.status == STARTED and not waitOnFlip:
                    theseKeys = eng_trial_kb.getKeys(keyList=['left','right','down'], ignoreKeys=["escape"], waitRelease=False)
                    _eng_trial_kb_allKeys.extend(theseKeys)
                    if len(_eng_trial_kb_allKeys):
                        eng_trial_kb.keys = _eng_trial_kb_allKeys[0].name  # just the first key pressed
                        eng_trial_kb.rt = _eng_trial_kb_allKeys[0].rt
                        eng_trial_kb.duration = _eng_trial_kb_allKeys[0].duration
                        # was this correct?
                        if (eng_trial_kb.keys == str(corrAns)) or (eng_trial_kb.keys == corrAns):
                            eng_trial_kb.corr = 1
                        else:
                            eng_trial_kb.corr = 0
                        # a response ends the routine
                        continueRoutine = False
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=ENG_TRIAL,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    ENG_TRIAL.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if ENG_TRIAL.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in ENG_TRIAL.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "ENG_TRIAL" ---
            for thisComponent in ENG_TRIAL.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for ENG_TRIAL
            ENG_TRIAL.tStop = globalClock.getTime(format='float')
            ENG_TRIAL.tStopRefresh = tThisFlipGlobal
            thisExp.addData('ENG_TRIAL.stopped', ENG_TRIAL.tStop)
            # Run 'End Routine' code from eng_trial_code
            
            thisExp.addData("blocco", "ENG")
            
            
            num = int(expInfo["participant"])
            
            if (num % 2) == 0:
                 thisExp.addData("order", "ITA_ENG")
            else:
                 thisExp.addData("order", "ENG_ITA")
            # check responses
            if eng_trial_kb.keys in ['', [], None]:  # No response was made
                eng_trial_kb.keys = None
                # was no response the correct answer?!
                if str(corrAns).lower() == 'none':
                   eng_trial_kb.corr = 1;  # correct non-response
                else:
                   eng_trial_kb.corr = 0;  # failed to respond (incorrectly)
            # store data for Loop_Eng (TrialHandler)
            Loop_Eng.addData('eng_trial_kb.keys',eng_trial_kb.keys)
            Loop_Eng.addData('eng_trial_kb.corr', eng_trial_kb.corr)
            if eng_trial_kb.keys != None:  # we had a response
                Loop_Eng.addData('eng_trial_kb.rt', eng_trial_kb.rt)
                Loop_Eng.addData('eng_trial_kb.duration', eng_trial_kb.duration)
            # the Routine "ENG_TRIAL" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "ITI" ---
            # create an object to store info about Routine ITI
            ITI = data.Routine(
                name='ITI',
                components=[iti_txt],
            )
            ITI.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for ITI
            ITI.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            ITI.tStart = globalClock.getTime(format='float')
            ITI.status = STARTED
            thisExp.addData('ITI.started', ITI.tStart)
            ITI.maxDuration = None
            # keep track of which components have finished
            ITIComponents = ITI.components
            for thisComponent in ITI.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "ITI" ---
            thisExp.currentRoutine = ITI
            ITI.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisLoop_Eng, 'status') and thisLoop_Eng.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *iti_txt* updates
                
                # if iti_txt is starting this frame...
                if iti_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    iti_txt.frameNStart = frameN  # exact frame index
                    iti_txt.tStart = t  # local t and not account for scr refresh
                    iti_txt.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(iti_txt, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'iti_txt.started')
                    # update status
                    iti_txt.status = STARTED
                    iti_txt.setAutoDraw(True)
                
                # if iti_txt is active this frame...
                if iti_txt.status == STARTED:
                    # update params
                    pass
                
                # if iti_txt is stopping this frame...
                if iti_txt.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > iti_txt.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        iti_txt.tStop = t  # not accounting for scr refresh
                        iti_txt.tStopRefresh = tThisFlipGlobal  # on global time
                        iti_txt.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'iti_txt.stopped')
                        # update status
                        iti_txt.status = FINISHED
                        iti_txt.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=ITI,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    ITI.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if ITI.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in ITI.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "ITI" ---
            for thisComponent in ITI.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for ITI
            ITI.tStop = globalClock.getTime(format='float')
            ITI.tStopRefresh = tThisFlipGlobal
            thisExp.addData('ITI.stopped', ITI.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if ITI.maxDurationReached:
                routineTimer.addTime(-ITI.maxDuration)
            elif ITI.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisLoop_Eng as finished
            if hasattr(thisLoop_Eng, 'status'):
                thisLoop_Eng.status = FINISHED
            # if awaiting a pause, pause now
            if Loop_Eng.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                Loop_Eng.status = STARTED
            thisExp.nextEntry()
            
        # completed nrepENG repeats of 'Loop_Eng'
        Loop_Eng.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # set up handler to look after randomisation of conditions etc
        Loop_Ita = data.TrialHandler2(
            name='Loop_Ita',
            nReps=nrepITA, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('conditions.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(Loop_Ita)  # add the loop to the experiment
        thisLoop_Ita = Loop_Ita.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisLoop_Ita.rgb)
        if thisLoop_Ita != None:
            for paramName in thisLoop_Ita:
                globals()[paramName] = thisLoop_Ita[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisLoop_Ita in Loop_Ita:
            Loop_Ita.status = STARTED
            if hasattr(thisLoop_Ita, 'status'):
                thisLoop_Ita.status = STARTED
            currentLoop = Loop_Ita
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisLoop_Ita.rgb)
            if thisLoop_Ita != None:
                for paramName in thisLoop_Ita:
                    globals()[paramName] = thisLoop_Ita[paramName]
            
            # --- Prepare to start Routine "ITA_TRIAL" ---
            # create an object to store info about Routine ITA_TRIAL
            ITA_TRIAL = data.Routine(
                name='ITA_TRIAL',
                components=[ita_trial_txt, ita_trial_kb],
            )
            ITA_TRIAL.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            ita_trial_txt.setColor(letterColor, colorSpace='rgb')
            ita_trial_txt.setText(parola)
            # create starting attributes for ita_trial_kb
            ita_trial_kb.keys = []
            ita_trial_kb.rt = []
            _ita_trial_kb_allKeys = []
            # store start times for ITA_TRIAL
            ITA_TRIAL.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            ITA_TRIAL.tStart = globalClock.getTime(format='float')
            ITA_TRIAL.status = STARTED
            thisExp.addData('ITA_TRIAL.started', ITA_TRIAL.tStart)
            ITA_TRIAL.maxDuration = None
            # keep track of which components have finished
            ITA_TRIALComponents = ITA_TRIAL.components
            for thisComponent in ITA_TRIAL.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "ITA_TRIAL" ---
            thisExp.currentRoutine = ITA_TRIAL
            ITA_TRIAL.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisLoop_Ita, 'status') and thisLoop_Ita.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *ita_trial_txt* updates
                
                # if ita_trial_txt is starting this frame...
                if ita_trial_txt.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    ita_trial_txt.frameNStart = frameN  # exact frame index
                    ita_trial_txt.tStart = t  # local t and not account for scr refresh
                    ita_trial_txt.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(ita_trial_txt, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'ita_trial_txt.started')
                    # update status
                    ita_trial_txt.status = STARTED
                    ita_trial_txt.setAutoDraw(True)
                
                # if ita_trial_txt is active this frame...
                if ita_trial_txt.status == STARTED:
                    # update params
                    pass
                
                # *ita_trial_kb* updates
                waitOnFlip = False
                
                # if ita_trial_kb is starting this frame...
                if ita_trial_kb.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    ita_trial_kb.frameNStart = frameN  # exact frame index
                    ita_trial_kb.tStart = t  # local t and not account for scr refresh
                    ita_trial_kb.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(ita_trial_kb, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'ita_trial_kb.started')
                    # update status
                    ita_trial_kb.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(ita_trial_kb.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(ita_trial_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if ita_trial_kb.status == STARTED and not waitOnFlip:
                    theseKeys = ita_trial_kb.getKeys(keyList=['left','right','down'], ignoreKeys=["escape"], waitRelease=False)
                    _ita_trial_kb_allKeys.extend(theseKeys)
                    if len(_ita_trial_kb_allKeys):
                        ita_trial_kb.keys = _ita_trial_kb_allKeys[0].name  # just the first key pressed
                        ita_trial_kb.rt = _ita_trial_kb_allKeys[0].rt
                        ita_trial_kb.duration = _ita_trial_kb_allKeys[0].duration
                        # was this correct?
                        if (ita_trial_kb.keys == str(corrAns)) or (ita_trial_kb.keys == corrAns):
                            ita_trial_kb.corr = 1
                        else:
                            ita_trial_kb.corr = 0
                        # a response ends the routine
                        continueRoutine = False
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=ITA_TRIAL,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    ITA_TRIAL.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if ITA_TRIAL.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in ITA_TRIAL.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "ITA_TRIAL" ---
            for thisComponent in ITA_TRIAL.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for ITA_TRIAL
            ITA_TRIAL.tStop = globalClock.getTime(format='float')
            ITA_TRIAL.tStopRefresh = tThisFlipGlobal
            thisExp.addData('ITA_TRIAL.stopped', ITA_TRIAL.tStop)
            # Run 'End Routine' code from ita_trial_code
            
            thisExp.addData("blocco", "ITA")
            
            num = int(expInfo["participant"])
            
            if (num % 2) == 0:
                 thisExp.addData("order", "ITA_ENG")
            else:
                 thisExp.addData("order", "ENG_ITA")
            # check responses
            if ita_trial_kb.keys in ['', [], None]:  # No response was made
                ita_trial_kb.keys = None
                # was no response the correct answer?!
                if str(corrAns).lower() == 'none':
                   ita_trial_kb.corr = 1;  # correct non-response
                else:
                   ita_trial_kb.corr = 0;  # failed to respond (incorrectly)
            # store data for Loop_Ita (TrialHandler)
            Loop_Ita.addData('ita_trial_kb.keys',ita_trial_kb.keys)
            Loop_Ita.addData('ita_trial_kb.corr', ita_trial_kb.corr)
            if ita_trial_kb.keys != None:  # we had a response
                Loop_Ita.addData('ita_trial_kb.rt', ita_trial_kb.rt)
                Loop_Ita.addData('ita_trial_kb.duration', ita_trial_kb.duration)
            # the Routine "ITA_TRIAL" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "ITI" ---
            # create an object to store info about Routine ITI
            ITI = data.Routine(
                name='ITI',
                components=[iti_txt],
            )
            ITI.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for ITI
            ITI.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            ITI.tStart = globalClock.getTime(format='float')
            ITI.status = STARTED
            thisExp.addData('ITI.started', ITI.tStart)
            ITI.maxDuration = None
            # keep track of which components have finished
            ITIComponents = ITI.components
            for thisComponent in ITI.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "ITI" ---
            thisExp.currentRoutine = ITI
            ITI.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisLoop_Ita, 'status') and thisLoop_Ita.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *iti_txt* updates
                
                # if iti_txt is starting this frame...
                if iti_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    iti_txt.frameNStart = frameN  # exact frame index
                    iti_txt.tStart = t  # local t and not account for scr refresh
                    iti_txt.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(iti_txt, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'iti_txt.started')
                    # update status
                    iti_txt.status = STARTED
                    iti_txt.setAutoDraw(True)
                
                # if iti_txt is active this frame...
                if iti_txt.status == STARTED:
                    # update params
                    pass
                
                # if iti_txt is stopping this frame...
                if iti_txt.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > iti_txt.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        iti_txt.tStop = t  # not accounting for scr refresh
                        iti_txt.tStopRefresh = tThisFlipGlobal  # on global time
                        iti_txt.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'iti_txt.stopped')
                        # update status
                        iti_txt.status = FINISHED
                        iti_txt.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=ITI,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    ITI.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if ITI.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in ITI.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "ITI" ---
            for thisComponent in ITI.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for ITI
            ITI.tStop = globalClock.getTime(format='float')
            ITI.tStopRefresh = tThisFlipGlobal
            thisExp.addData('ITI.stopped', ITI.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if ITI.maxDurationReached:
                routineTimer.addTime(-ITI.maxDuration)
            elif ITI.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisLoop_Ita as finished
            if hasattr(thisLoop_Ita, 'status'):
                thisLoop_Ita.status = FINISHED
            # if awaiting a pause, pause now
            if Loop_Ita.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                Loop_Ita.status = STARTED
            thisExp.nextEntry()
            
        # completed nrepITA repeats of 'Loop_Ita'
        Loop_Ita.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # set up handler to look after randomisation of conditions etc
        Loop_break = data.TrialHandler2(
            name='Loop_break',
            nReps=nrepBreak, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
            isTrials=False, 
        )
        thisExp.addLoop(Loop_break)  # add the loop to the experiment
        thisLoop_break = Loop_break.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisLoop_break.rgb)
        if thisLoop_break != None:
            for paramName in thisLoop_break:
                globals()[paramName] = thisLoop_break[paramName]
        
        for thisLoop_break in Loop_break:
            Loop_break.status = STARTED
            if hasattr(thisLoop_break, 'status'):
                thisLoop_break.status = STARTED
            currentLoop = Loop_break
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            # abbreviate parameter names if possible (e.g. rgb = thisLoop_break.rgb)
            if thisLoop_break != None:
                for paramName in thisLoop_break:
                    globals()[paramName] = thisLoop_break[paramName]
            
            # --- Prepare to start Routine "BREAK" ---
            # create an object to store info about Routine BREAK
            BREAK = data.Routine(
                name='BREAK',
                components=[break_txt, break_kb],
            )
            BREAK.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # create starting attributes for break_kb
            break_kb.keys = []
            break_kb.rt = []
            _break_kb_allKeys = []
            # store start times for BREAK
            BREAK.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            BREAK.tStart = globalClock.getTime(format='float')
            BREAK.status = STARTED
            thisExp.addData('BREAK.started', BREAK.tStart)
            BREAK.maxDuration = None
            # keep track of which components have finished
            BREAKComponents = BREAK.components
            for thisComponent in BREAK.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "BREAK" ---
            thisExp.currentRoutine = BREAK
            BREAK.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisLoop_break, 'status') and thisLoop_break.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *break_txt* updates
                
                # if break_txt is starting this frame...
                if break_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    break_txt.frameNStart = frameN  # exact frame index
                    break_txt.tStart = t  # local t and not account for scr refresh
                    break_txt.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(break_txt, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    break_txt.status = STARTED
                    break_txt.setAutoDraw(True)
                
                # if break_txt is active this frame...
                if break_txt.status == STARTED:
                    # update params
                    pass
                
                # *break_kb* updates
                waitOnFlip = False
                
                # if break_kb is starting this frame...
                if break_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    break_kb.frameNStart = frameN  # exact frame index
                    break_kb.tStart = t  # local t and not account for scr refresh
                    break_kb.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(break_kb, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    break_kb.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(break_kb.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(break_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if break_kb.status == STARTED and not waitOnFlip:
                    theseKeys = break_kb.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                    _break_kb_allKeys.extend(theseKeys)
                    if len(_break_kb_allKeys):
                        break_kb.keys = _break_kb_allKeys[-1].name  # just the last key pressed
                        break_kb.rt = _break_kb_allKeys[-1].rt
                        break_kb.duration = _break_kb_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=BREAK,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    BREAK.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if BREAK.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in BREAK.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "BREAK" ---
            for thisComponent in BREAK.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for BREAK
            BREAK.tStop = globalClock.getTime(format='float')
            BREAK.tStopRefresh = tThisFlipGlobal
            thisExp.addData('BREAK.stopped', BREAK.tStop)
            # the Routine "BREAK" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisLoop_break as finished
            if hasattr(thisLoop_break, 'status'):
                thisLoop_break.status = FINISHED
            # if awaiting a pause, pause now
            if Loop_break.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                Loop_break.status = STARTED
        # completed nrepBreak repeats of 'Loop_break'
        Loop_break.status = FINISHED
        
        
        # --- Prepare to start Routine "SWITCH" ---
        # create an object to store info about Routine SWITCH
        SWITCH = data.Routine(
            name='SWITCH',
            components=[],
        )
        SWITCH.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from switch_code
        nrepBreak = 0    
        temp = nrepENG
        nrepENG = nrepITA
        nrepITA = temp
        # store start times for SWITCH
        SWITCH.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        SWITCH.tStart = globalClock.getTime(format='float')
        SWITCH.status = STARTED
        thisExp.addData('SWITCH.started', SWITCH.tStart)
        SWITCH.maxDuration = None
        # keep track of which components have finished
        SWITCHComponents = SWITCH.components
        for thisComponent in SWITCH.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "SWITCH" ---
        thisExp.currentRoutine = SWITCH
        SWITCH.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisLoop_controbilanciamento, 'status') and thisLoop_controbilanciamento.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=SWITCH,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                SWITCH.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if SWITCH.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in SWITCH.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "SWITCH" ---
        for thisComponent in SWITCH.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for SWITCH
        SWITCH.tStop = globalClock.getTime(format='float')
        SWITCH.tStopRefresh = tThisFlipGlobal
        thisExp.addData('SWITCH.stopped', SWITCH.tStop)
        # the Routine "SWITCH" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisLoop_controbilanciamento as finished
        if hasattr(thisLoop_controbilanciamento, 'status'):
            thisLoop_controbilanciamento.status = FINISHED
        # if awaiting a pause, pause now
        if Loop_controbilanciamento.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Loop_controbilanciamento.status = STARTED
    # completed 2.0 repeats of 'Loop_controbilanciamento'
    Loop_controbilanciamento.status = FINISHED
    
    
    # --- Prepare to start Routine "THANKS" ---
    # create an object to store info about Routine THANKS
    THANKS = data.Routine(
        name='THANKS',
        components=[thanks_txt, thanks_kb],
    )
    THANKS.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for thanks_kb
    thanks_kb.keys = []
    thanks_kb.rt = []
    _thanks_kb_allKeys = []
    # store start times for THANKS
    THANKS.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    THANKS.tStart = globalClock.getTime(format='float')
    THANKS.status = STARTED
    thisExp.addData('THANKS.started', THANKS.tStart)
    THANKS.maxDuration = None
    # keep track of which components have finished
    THANKSComponents = THANKS.components
    for thisComponent in THANKS.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "THANKS" ---
    thisExp.currentRoutine = THANKS
    THANKS.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *thanks_txt* updates
        
        # if thanks_txt is starting this frame...
        if thanks_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            thanks_txt.frameNStart = frameN  # exact frame index
            thanks_txt.tStart = t  # local t and not account for scr refresh
            thanks_txt.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(thanks_txt, 'tStartRefresh')  # time at next scr refresh
            # update status
            thanks_txt.status = STARTED
            thanks_txt.setAutoDraw(True)
        
        # if thanks_txt is active this frame...
        if thanks_txt.status == STARTED:
            # update params
            pass
        
        # *thanks_kb* updates
        waitOnFlip = False
        
        # if thanks_kb is starting this frame...
        if thanks_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            thanks_kb.frameNStart = frameN  # exact frame index
            thanks_kb.tStart = t  # local t and not account for scr refresh
            thanks_kb.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(thanks_kb, 'tStartRefresh')  # time at next scr refresh
            # update status
            thanks_kb.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(thanks_kb.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(thanks_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if thanks_kb.status == STARTED and not waitOnFlip:
            theseKeys = thanks_kb.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _thanks_kb_allKeys.extend(theseKeys)
            if len(_thanks_kb_allKeys):
                thanks_kb.keys = _thanks_kb_allKeys[-1].name  # just the last key pressed
                thanks_kb.rt = _thanks_kb_allKeys[-1].rt
                thanks_kb.duration = _thanks_kb_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=THANKS,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            THANKS.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if THANKS.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in THANKS.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "THANKS" ---
    for thisComponent in THANKS.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for THANKS
    THANKS.tStop = globalClock.getTime(format='float')
    THANKS.tStopRefresh = tThisFlipGlobal
    thisExp.addData('THANKS.stopped', THANKS.tStop)
    thisExp.nextEntry()
    # the Routine "THANKS" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    # Run 'End Experiment' code from code
    voglio_un_errore
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)

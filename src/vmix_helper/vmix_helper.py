#################################################Options section
version = '0.9.7'
vmix_process_name = 'vmix64.exe'
vmix_port = 8088
http_file_server_port = 80
http_file_server_idle_timeout = 60
http_file_server_keep_partial_minutes = 10
menu_settings = {'enable_auto_powerpoint_pause':True,
                 'enable_framing_layout_on_click_output_window':True
                }

font_family = 'Segoe UI'
font_size = 10
font_weight = 'normal'

restart_inputs_shortcut = 'Ctrl+Shift+R'
restart_inputs_exclude_active_shortcut = 'Ctrl+Shift+Q'

sites_no_need_to_refetch = ['youtube.com']
sites_using_vtt_subtitles = ['vkvideo.ru','tiktok.com']
sites_need_more_than_try = ['tiktok.com']

options = {
    vmix_process_name: {
        'call_functions': True,
        'send_key_stroks_to_vmix': False,
        'need_to_activate': False,
        'make_sure_its_always_on_top': False,
        'send_keys_to_first_match': True,
        'send_wm_keyup_also': True,
        'window_title_contain': ['vmix', 'find control'],
        'window_title_not_contain': ['screen'],
        'window_class_contain': ['windowsforms10'],
        'dont_activate_if_window_class_exist': [],
        'dont_activate_if_process_exist': [],
        'keys': {
            'page down': {
                'call_functions': {
                    '': [
                        {
                            'function_name': 'nextitem',
                            'input': 'active',
                            'call_same_function_to_layers_input': True,
                            'call_only_if_vmix_foreground': False
                        }
                    ]
                },
                'send_key_stroks_to_vmix': {
                    '': 'page down'
                }
            },
            'page up': {
                'call_functions': {
                    '': [
                        {
                            'function_name': 'previousitem',
                            'input': 'active',
                            'call_same_function_to_layers_input': True,
                            'call_only_if_vmix_foreground': False
                        }
                    ]
                },
                'send_key_stroks_to_vmix': {
                    '': 'page up'
                }
            },
            'f5': {
                'call_functions': {
                    '': [
                        {
                            'function_name': 'selectindex',
                            'input': 'active',
                            'value':'1',
                            'call_same_function_to_layers_input': True,
                            'call_only_if_vmix_foreground': False
                        }
                    ]
                },
                'send_key_stroks_to_vmix': {
                    '': 'f5'
                }
            },
            'esc': {
                'call_functions': {
                    '': [
                        {
                            'function_name': 'selectindex',
                            'input': 'active',
                            'value':'1',
                            'call_same_function_to_layers_input': True,
                            'call_only_if_vmix_foreground': False
                        }
                    ]
                },
                'send_key_stroks_to_vmix': {
                    '': 'f5'
                }
            },
        }
    },
    'powerpnt.exe': {
        'enable':True,
        'need_to_activate':True,
        'make_sure_its_always_on_top':True,
        'send_keys_to_first_match':True,
        'send_wm_keyup_also':True,
        'window_title_contain':[],
        'window_title_not_contain': [],
        'window_class_contain':['screenclass'],
        'dont_activate_if_window_class_exist':[],
        'dont_activate_if_process_exist':[],
        'keys':{
            'page down':{
                '':'page down',
            },
            'page up':{
                '':'page up',
            },
            'f5':{
                '':'home',
            },
            'esc':{
                '':'home',
            }
        }
    },
    'foreground': {
        'enable':True,
        'need_to_activate':True,
        'make_sure_its_always_on_top':False,
        'send_wm_keyup_also':True,
        'dont_activate_if_window_class_exist':[],
        'dont_activate_if_process_exist':['powerpnt.exe']
    }
}
#################################################Options section
#################################################translation section
####################english translation
translation_dict = {
    'About':
        'About',
    'Update python required modules':
        'Update python required modules',
    'Run on startup':
        'Run on startup',
    'FFmpeg/Gstreamer (Test)':
        'FFmpeg/Gstreamer (Test)',
    'Save PDF as images':
        'Save PDF as images',
    'HTTP file server to receive files':
        'HTTP file server to receive files',
    'Restart free trial':
        'Restart free trial',
    'Tools to install':
        'Tools to install',
    'Virtual Display Driver':
        'Virtual Display Driver',
    'VB-CABLE Virtual Audio Device':
        'VB-CABLE Virtual Audio Device',
    'FFmpeg':
        'FFmpeg',
    'K-Lite Codec Pack':
        'K-Lite Codec Pack',
    'Gstreamer':
        'Gstreamer',
    'VLC':
        'VLC',
    'MediaMTX':
        'MediaMTX',
    'Windhawk':
        'Windhawk',
    'Media Foundation Codecs For Windows 10 and 11':
        'Media Foundation Codecs For Windows 10 and 11',
    'Fullscreen':
        'Fullscreen',
    'Patch vMix settings':
        'Patch vMix settings',
    'Video downloader (YouTube/TikTok/etc)':
        'Video downloader (YouTube/TikTok/etc)',
    'Enable Virtual Display':
        'Enable Virtual Display',
    'Stop powerpoint input from autoplay':
        'Stop powerpoint input from autoplay',
    'Enable layers selection by mouse':
        'Enable layers selection by mouse',
    'Exit':
        'Exit',
    'Make sure python and pip is added to system environment variable PATH.':
        'Make sure python and pip is added to system environment variable PATH.',
    'vMix Helper && echo Please update python to version ^>=3.12':
        'vMix Helper && echo Please update python to version ^>=3.12',
    'vMix Helper installing required python module':
        'vMix Helper installing required python module',
    'PLEASE_INSTALL_GSTREAMER':
        'PLEASE_INSTALL_GSTREAMER',
    'vMix Helper version':
        'vMix Helper version',
    'Do you want to check for update?':
        'Do you want to check for update?',
    'Go to "Tools to install" Submenu to install.':
        'Go to "Tools to install" Submenu to install.',
    'ffmpeg not found!!.':
        'ffmpeg not found!!.',
    'Enter URL: ':
        'Enter URL: ',
    'Invalid URL! Please enter valid URL like "https://www.youtube.com/watch?v=ZJKLVXlPJfY".':
        'Invalid URL! Please enter valid URL like "https://www.youtube.com/watch?v=ZJKLVXlPJfY".',
    'Audio only':
        'Audio only',
    'Enter Number: ':
        'Enter Number: ',
    'Invalid choice! Please enter a number between 1 and 7.':
        'Invalid choice! Please enter a number between 1 and 7.',
    'Invalid choice! Please enter a number between 1 and 3.':
        'Invalid choice! Please enter a number between 1 and 3.',
    'Do you want to pause after finish?':
        'Do you want to pause after finish?',
    'Yes':
        'Yes',
    'No':
        'No',
    'Hit ENTER to exit...':
        'Hit ENTER to exit...',
    'Error':
        'Error',
    'Not able to enable Virtual Screen Make sure you installed the driver.':
        'Not able to enable Virtual Screen Make sure you installed the driver.',
    'Not able to disable Virtual Screen, try to disable it from Device manager.':
        'Not able to disable Virtual Screen, try to disable it from Device manager.',
    'Confirmation':
        'Confirmation',
    'Are you sure you want to patch vMix settings?':
        'Are you sure you want to patch vMix settings?',
    'PATCH_SETTINGS':
        '''
These settings will be affected and set to:
Hide Cursor = True
On Top = True
Video Renderer = EVR
Application Priority = High
High Output Performance Mode = True
FFmpeg Extensions = *.here
Direct Show Settings = Auto
Web Controler = Enabled
Web Controler Port = 8088
External Output:
    External 1 => vMix Video / Streaming = Enable
    External 2 => vMix Video / Streaming = Enable
    External 3 => vMix Video / Streaming = Enable
    External 4 => vMix Video / Streaming = Enable
    ''',
    'Info':
        'Info',
    'Main Output':
        'Main Output',
    'Output 2':
        'Output 2',
    'Output 3':
        'Output 3',
    'Output 4':
        'Output 4',
    'Stretch it':
        'Stretch it',
    'None':
        'None',
    'Settings file patched successfully please restart vMix to take affect.':
        'Settings file patched successfully please restart vMix to take affect.',
    'here!':
        'here!',
    'PDF to image':
        'PDF to image',
    'Save settings :':
        'Save settings :',
    'File : ':
        'File : ',
    'Browse':
        'Browse',
    'Save Folder : ':
        'Save Folder : ',
    'DPI : ':
        'DPI : ',
    'Rotation : ':
        'Rotation : ',
    'Flip horizontal.':
        'Flip horizontal.',
    'Flip vertical.':
        'Flip vertical.',
    'Save':
        'Save',
    'Open file:':
        'Open file:',
    'Save folder:':
        'Save folder:',
    'Convert':
        'Convert',
    'Convert And Import to vMix':
        'Convert And Import to vMix',
    'Download and extract and run VDD.Control.*.zip.':
        'Download and extract and run VDD.Control.*.zip.',
    'Download and extract and run VBCABLE_Driver_Pack*.zip.':
        'Download and extract and run VBCABLE_Driver_Pack*.zip.',
    'Download ffmpeg-master-latest-win64-gpl.zip and extract it to C:\\ffmpeg and add it to system variable PATH. see https://www.youtube.com/watch?v=rWVaxSWvxUQ':
        'Download ffmpeg-master-latest-win64-gpl.zip and extract it to C:\\ffmpeg and add it to system variable PATH. see https://www.youtube.com/watch?v=rWVaxSWvxUQ',
    'Remove haali splitter first and download and install the mega version.':
        'Remove haali splitter first and download and install the mega version.',
    'Go to download section on the bottom.':
        'Go to download section on the bottom.',
    'Download and install MinGW 64-bit version runtime installer.':
        'Download and install MinGW 64-bit version runtime installer.',
    'Download and install VLC then copy folder "C:\\Program Files\\VideoLAN\\VLC" to "C:\\ProgramData\\vMix" and rename it to vlc64':
        'Download and install VLC then copy folder "C:\\Program Files\\VideoLAN\\VLC" to "C:\\ProgramData\\vMix" and rename it to vlc64',
    'Download and extract mediamtx_v*_windows_amd64.zip':
        'Download and extract mediamtx_v*_windows_amd64.zip',
    'Number of running processes':
        'Number of running processes',
    'Stopped running.':
        'Stopped running.',
    'ffplay is not installed. Please install ffmpeg and add it to system environment variable PATH.':
        'ffplay is not installed. Please install ffmpeg and add it to system environment variable PATH.',
    'Close all full screens':
        'Close all full screens',
    'Upload':
        'Upload',
    'Choose Files':
        'Choose Files',
    'Add More Files':
        'Add More Files',
    'Upload Files':
        'Upload Files',
    'No Chosen Files':
        'No Chosen Files',
    'Failed Uploads:':
        'Failed Uploads:',
    'No Errors':
        'No Errors',
    'Upload More Files':
        'Upload More Files',
    'Not found':
        'Not found',
    'Fatal error':
        'Fatal error',
    'Server may already running.':
        'Server may already running.',
    'Failed to get local ip address.\nMake sure you are connected to a network.':
        'Failed to get local ip address.\nMake sure you are connected to a network.',
    'Server is now running':
        'Server is now running',
    'vMix Helper HTTP server':
        'vMix Helper HTTP server',
    'Make the other device go to':
        'Make the other device go to',
    'And make sure it\'s connected to the same network':
        'And make sure it\'s connected to the same network',
    'Keep this window open for the server to be online':
        'Keep this window open for the server to be online',
    'All uploaded files will be saved to desktop folder':
        'All uploaded files will be saved to desktop folder',
    'Click OK to close the server':
        'Click OK to close the server',
    'Content-Type must be multipart/form-data':
        'Content-Type must be multipart/form-data',
    "Content doesn't begin with boundary":
        "Content doesn't begin with boundary",
    'Streaming Error:':
        'Streaming Error:',
    'Upload Results':
        'Upload Results',
    'Cut':
        'Cut',
    'Copy':
        'Copy',
    'Paste':
        'Paste',
    'Profiles:':
        'Profiles:',
    'Profile: ':
        'Profile: ',
    'Profile settings :':
        'Profile settings :',
    'Destination preset: ':
        'Destination preset: ',
    'Destination: ':
        'Destination: ',
    'Input video device: ':
        'Input video device: ',
    'Input audio device: ':
        'Input audio device: ',
    'Video encoder: ':
        'Video encoder: ',
    'Encoder preset: ':
        'Encoder preset: ',
    'Encoder profile: ':
        'Encoder profile: ',
    'Output video dimension: ':
        'Output video dimension: ',
    'Output video bitrate (kbps): ':
        'Output video bitrate (kbps): ',
    'Numbers of threads: ':
        'Numbers of threads: ',
    'Output video frame rate (fps): ':
        'Output video frame rate (fps): ',
    'Output audio encoder and settings: ':
        'Output audio encoder and settings: ',
    'Output audio bitrate (kbps): ':
        'Output audio bitrate (kbps): ',
    'Input buffer settings: ':
        'Input buffer settings: ',
    'Output buffer size (packets): ':
        'Output buffer size (packets): ',
    'Enable output buffer flush immediately.':
        'Enable output buffer flush immediately.',
    'Show console window.':
        'Show console window.',
    'Enable experimental (Required for AV1 encoding for stream).':
        'Enable experimental (Required for AV1 encoding for stream).',
    'Enable output audio.':
        'Enable output audio.',
    'Command :':
        'Command :',
    'The command':
        'The command',
    'Command template for one destination':
        'Command template for one destination',
    'Command template for multiple destinations':
        'Command template for multiple destinations',
    'Remove This Profile':
        'Remove This Profile',
    'Restore default':
        'Restore default',
    'Get address':
        'Get address',
    'Close all processes':
        'Close all processes',
    'Save Settings':
        'Save Settings',
    'Start':
        'Start',
    'Change settings profile name.':
        'Change settings profile name.',
    'Set a name for destination preset.':
        'Set a name for destination preset.',
    'Settings saved successful in':
        'Settings saved successful in',
    'Successful':
        'Successful',
    'Failed':
        'Failed',
    'Failed to delete this profile':
        'Failed to delete this profile',
    'Save file as:':
        'Save file as:',
    'Closing processes in progress please wait and try again.':
        'Closing processes in progress please wait and try again.',
    'Successfully started. You will get a message if process stopped.':
        'Successfully started. You will get a message if process stopped.',
    'NEW_PROFILE (KEEP_PREVIOUS_SETTINGS)':
        'NEW_PROFILE (KEEP_PREVIOUS_SETTINGS)',
    'NEW_PROFILE (DEFAULT_SETTINGS)':
        'NEW_PROFILE (DEFAULT_SETTINGS)',
    'Save to file':
        'Save to file',
    'Save to file (Open file browser)':
        'Save to file (Open file browser)',
    'Intel GPU, Not all GPU supports':
        'Intel GPU, Not all GPU supports',
    'Nvidia GPU, Not all GPU supports':
        'Nvidia GPU, Not all GPU supports',
    'AMD GPU, Not all GPU supports':
        'AMD GPU, Not all GPU supports',
    'CPU':
        'CPU',
    'All Available':
        'All Available',
    'HLS Template 3 Resolutions':
        'HLS Template 3 Resolutions',
    'Gstreamer send stream webrtc h264':
        'Gstreamer send stream webrtc h264',
    'Send to webrtc server (Gstreamer)':
        'Send to webrtc server (Gstreamer)',
    'Gstreamer receive webrtc h264 stream to srt listen mode on http://127.0.0.1:1234)':
        'Gstreamer receive webrtc h264 stream to srt listen mode on http://127.0.0.1:1234)',
    'Gstreamer webrtc server (Gstreamer) signaller and info':
        'Gstreamer webrtc server (Gstreamer) signaller and info',
    'Send to rtsp tcp server':
        'Send to rtsp tcp server',
    'Send to rtsp udp server':
        'Send to rtsp udp server',
    'ffmpeg as a SRT server (accept one client)':
        'ffmpeg as a SRT server (accept one client)',
    'ffmpeg as a SRT server (accept one client) and save to file (Multiple destinations)':
        'ffmpeg as a SRT server (accept one client) and save to file (Multiple destinations)',
    'Send to youtube live':
        'Send to youtube live',
    'Send to YouTube Live and save to file (Multiple destinations)':
        'Send to YouTube Live and save to file (Multiple destinations)',
    'Please select file input.':
        'Please select file input.',
    'Primary':
        'Primary',
    'Convert PDF to Pictures':
        'Convert PDF to Pictures',
    'DONE':
        'DONE',
    'winget.exe not found do you want to install it ?':
        'winget.exe not found do you want to install it ?',
    'Click To close the server':
        'Click To close the server',
    'Restart all inputs\t':
        'Restart all inputs\t',
    'Are you sure you want to stop the server?':
        'Are you sure you want to stop the server?',
    'External Output\'s must be enabled from settings window, Then click "External" button on vMix\'s main window at the bottom.':
        'External Output\'s must be enabled from settings window, Then click "External" button on vMix\'s main window at the bottom.',
    'Keep this window open to receive files':
        'Keep this window open to receive files',
    'Reset and pause all inputs':
        'Reset and pause all inputs',
    'Reset and pause all inputs exclude Active':
        'Reset and pause all inputs exclude Active',
    'Hotkey definitions must be a valid non-empty string.':
        'Hotkey definitions must be a valid non-empty string.',
    'The callback argument must be a callable execution target.':
        'The callback argument must be a callable execution target.',
    'The "args" parameter must be wrapped in a tuple. Example: args=("value",)':
        'The "args" parameter must be wrapped in a tuple. Example: args=("value",)',
    'The key symbol':
        'The key symbol',
    'is invalid.':
        'is invalid.',
    'Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is':
        'Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is',
    'If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.':
        'If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.',
    'Failed to fetch video details:':
        'Failed to fetch video details:',
    'Download completed successfully!':
        'Download completed successfully!',
    'An error occurred:':
        'An error occurred:',
    'Download':
        'Download',
    'Close':
        'Close',
    'URL:':
        'URL:',
    'Get Info':
        'Get Info',
    'Processing / Merging Final File...':
        'Processing / Merging Final File...',
    'Downloading...':
        'Downloading...',
    'at':
        'at',
    'ETA':
        'ETA',
    'elapsed':
        'elapsed',
    'Edit the script code':
        'Edit the script code',
    'Stop Powerpoint/Photos input from autoplay when transition':
        'Stop Powerpoint/Photos input from autoplay when transition',
    'PDF to pictures':
        'PDF to pictures',
    'Settings :':
        'Settings :',
    'OK':
        'OK',
    'Live / Unknown':
        'Live / Unknown',
    'Unknown Title':
        'Unknown Title',
    'Best Available Quality (Auto)':
        'Best Available Quality (Auto)',
    'Failed to load image':
        'Failed to load image',
    'Audio Only':
        'Audio Only',
    'Size':
        'Size',
    'Language':
        'Language',
    'vMix is not running.':
        'vMix is not running.',
    'Advance':
        'Advance',
    'Basic':
        'Basic',
    'Video Downloader yt-dlp GUI':
        'Video Downloader yt-dlp GUI',
    'Video':
        'Video',
    'Audio':
        'Audio',
    'Success':
        'Success',
    'Preparing download...':
        'Preparing download...',
    'Fragment':
        'Fragment',
    'Completed':
        'Completed',
    'of':
        'of',
    'User cancelled the download.':
        'User cancelled the download.',
    'ffmpeg error -> Incompatible files formats.':
        'ffmpeg error -> Incompatible files formats.',
    'yt-dlp Update available (Update now)':
        'yt-dlp Update available (Update now)',
    'Embed Subtitles.':
        'Embed Subtitles.',
    'vMix-Helper Video Downloader Chrome/Edge Extension':
        'vMix-Helper Video Downloader Chrome/Edge Extension',
    'Subtitles':
        'Subtitles',
    'Auto Generated':
        'Auto Generated',
    'UNKNOWN':
        'UNKNOWN',
    'FPS':
        'FPS',
    'Uploading:':
        'Uploading:',
    'Upload Results:':
        'Upload Results:',
    'Subtitle Format':
        'Subtitle Format',
    'Saving progress.':
        'Saving progress.',
    'The screens are in duplicate mode, Change the mode to extend.':
        'The screens are in duplicate mode, Change the mode to extend.',
    'Selected:':
        'Selected:',
    'Starting upload...':
        'Starting upload...',
    'Finishing upload...':
        'Finishing upload...',
    'Speed':
        'Speed',
    'Elapsed':
        'Elapsed',
    'Stalled':
        'Stalled',
    'Cancel':
        'Cancel',
    'Upload cancelled.':
        'Upload cancelled.',
    'The screen will stay on until the upload finishes.':
        'The screen will stay on until the upload finishes.',
    'Keep this screen on until the upload finishes.':
        'Keep this screen on until the upload finishes.',
    'Paused:':
        'Paused:',
    'Connection lost. The upload will continue automatically from where it stopped.':
        'Connection lost. The upload will continue automatically from where it stopped.',
    'Continuing an unfinished upload from':
        'Continuing an unfinished upload from',
    'This file can no longer be read. Choose it again and upload: it will continue where it stopped.':
        'This file can no longer be read. Choose it again and upload: it will continue where it stopped.',
    'Could not save the file:':
        'Could not save the file:'
}
#################################################translation section
def t(string):
    if string in translation_dict and translation_dict[string]!='':
        return translation_dict[string]
    return string

import os
import subprocess
import sys

if sys.version_info < (3, 12):
    subprocess.Popen(f'cmd.exe /k "echo {t("vMix Helper && echo Please update python to version ^>=3.12")}"',creationflags=subprocess.CREATE_NEW_CONSOLE)
    os._exit(1)

import psutil

IS_FROZEN = getattr(sys, 'frozen', False) or '__compiled__' in globals()
IS_EXE = IS_FROZEN or not sys.argv[0].lower().endswith(('.py', '.pyw'))

def app_exe_path():
    exe = os.path.abspath(sys.argv[0])
    if not exe.lower().endswith('.exe'):
        exe += '.exe'
    return exe

def is_same_application(process):
    current = psutil.Process()
    if process.pid == current.pid:
        return False
    if IS_FROZEN:
        return process.name().lower() == current.name().lower()
    if 'python' not in process.name().lower():
        return False
    def stem(path):
        return os.path.splitext(os.path.basename(path))[0].lower()
    script_name = stem(sys.argv[0])
    return any(stem(arg) == script_name for arg in process.cmdline())

def is_already_running():
    pidfile = os.path.join(os.environ.get('TEMP', ''), 'vmix-helper.pid')
    pid = 0
    with suppress(Exception):
        if os.path.exists(pidfile):
            with open(pidfile, 'r') as f:
                pid = int(f.read().strip())
            if psutil.pid_exists(pid):
                process = psutil.Process(pid)
                if is_same_application(process):
                    return True
    try:    
        with open(pidfile, 'w') as f:
            f.write(str(os.getpid()))
        return False
    except:
        return False
    
import time
import ctypes
import pystray
import requests
import mouse
import win32gui
import tkinter as tk
from PIL import Image, ImageTk
import base64
from io import BytesIO
import win32process
import win32con
import win32api
import win32event
import threading
import queue
import html as html_lib
from ctypes import Array, Structure, Union, _Pointer, _SimpleCData, wintypes, c_int, CFUNCTYPE, POINTER
from ctypes.wintypes import DWORD, BOOL, HHOOK, WPARAM, LPARAM, HMODULE, LPCWSTR
import xml.etree.ElementTree as ET
import glob
from win32api import MapVirtualKey
from random import randint
import pickle
from collections import OrderedDict
import copy
import re
from tkinter import ttk, StringVar, IntVar, BooleanVar, messagebox, PhotoImage, filedialog
from tkinter.font import Font
import signal
from datetime import datetime, timedelta
import win32com.shell.shell as shell
import random
import string
import multiprocessing
import gc
from pathlib import Path
import winreg
import atexit
import asyncio
import io
import functools
import websockets
import yt_dlp
from yt_dlp.downloader.external import _BY_NAME, ExternalFD
from yt_dlp.utils.networking import normalize_url as escape_url
from yt_dlp.networking.exceptions import TransportError
from yt_dlp.utils import (
    DownloadError,
    DownloadCancelled,
    Popen,
    _configuration_args,
    traverse_obj,
    find_available_port,
    extract_basic_auth,
    sanitize_url,
    cli_option
)
import uuid
import json
import http.cookiejar
import enum
import sys
from contextlib import contextmanager
from array import array
from contextlib import suppress
import traceback
########################################Globals section######################################################################################################################################################################

icon_base64 = 'AAABAAEAICAAAAEAIACoEAAAFgAAACgAAAAgAAAAQAAAAAEAIAAAAAAAABAAAMqZAADKmQAAAAAAAAAAAAAZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPpsAML/AL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIAvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+mwAwv8AvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgC9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6bADC/wC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSzu3YiAL14JGy9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPpsAML/AL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIAvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+mwAwv8AvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgC9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6bADC/wC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSzu3YiAL14JGy9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPpsAML/AL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIAvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+mwAwv8AvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgC9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6/xmk+v8ZpPr/GaT6bADC/wC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSzu3YiAb14JGy9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP8YpPtsGKT7bBik+2wYpPtsGKT7bBik+2wYpPtsGKT7bBik+20YpPsuAMH/AL14JEe9eCRuvXgkbL14JGy9eCRsvXgkbL14JGy9eCRsvXgkbr14JEy7diIAvXgkLr14JG29eCRsvXgkbL14JGy9eCRsvXgkbL14JGy9eCRsvXgkbAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAvXgks714JLO9eCSzvXgks714JLO9eCSzvXgks714JLO9eCS0vXgkTL15JAC9eCR1vXgktr14JLO9eCSzvXgks714JLO9eCSzvXgks714JLa9eCR+u3YiAL14JEy9eCS0vXgks714JLO9eCSzvXgks714JLO9eCSzvXgks714JLO9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIBvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgC9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkbL15JAC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSzu3YiAL14JGy9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIAvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgC9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkbL15JAC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSzu3YiAL14JGy9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLO7diIAvXgkbL14JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks7t2IgG9eCRsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkp714JKe9eCSnvXgkp714JKe9eCSnvXgkp714JKe9eCSovXgkR715JAC9eCRuvXgkqr14JKe9eCSnvXgkp714JKe9eCSnvXgkp714JKq9eCR1u3YiAL14JEe9eCSovXgkp714JKe9eCSnvXgkp714JKe9eCSnvXgkp714JKcAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAL14JGy9eCRsvXgkbL14JGy9eCRsvXgkbL14JGy9eCRsvXgkbb14JC69eSQAvXgkR714JG69eCRsvXgkbL14JGy9eCRsvXgkbL14JGy9eCRuvXgkTP8AAABJtkEuSbZBbUm2QWxJtkFsSbZBbEm2QWxJtkFsSbZBbEm2QWxJtkFsvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkbL15JAC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSz/wAAAUm2QWxJtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLP/AAAASbZBbEm2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks/8AAABJtkFsSbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkbL15JAC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSz/wAAAEm2QWxJtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLP/AAAASbZBbEm2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks/8AAABJtkFsSbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgkbL15JAC9eCSnvXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCSz/wAAAEm2QWxJtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCRsvXkkAL14JKe9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JLP/AAAASbZBbEm2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JGy9eSQAvXgkp714JP+9eCT/vXgk/714JP+9eCT/vXgk/714JP+9eCT/vXgks/8AAABJtkFsSbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/SbZB/0m2Qf9JtkH/ACAEAAAgBAAAIAQAACAEAAAgBAAAIAQAACAEAAAgBAAAIAAAACAEAP////8AIAQAACAAAAAgBAAAIAQAACAEAAAgBAAAIAQAACAEAAAgAAAAIAQA/////wAgBAAAIAAAACAEAAAgBAAAIAQAACAEAAAgBAAAIAQAACAEAAAgBAA='
icon = Image.open(BytesIO(base64.b64decode(icon_base64)))
UPLOAD_KEEP_AWAKE_VIDEO = 'AAAAIGZ0eXBpc29tAAACAGlzb21pc28yYXZjMW1wNDEAAAZ1bW9vdgAAAGxtdmhkAAAAAAAAAAAAAAAAAAAD6AAAB9AAAQAAAQAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAwAAApp0cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAABAAAAAAAAB9AAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAABAAAAAQAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAAfQAAAAAAABAAAAAAISbWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAAAoAAAAUABVxAAAAAAALWhkbHIAAAAAAAAAAHZpZGUAAAAAAAAAAAAAAABWaWRlb0hhbmRsZXIAAAABvW1pbmYAAAAUdm1oZAAAAAEAAAAAAAAAAAAAACRkaW5mAAAAHGRyZWYAAAAAAAAAAQAAAAx1cmwgAAAAAQAAAX1zdGJsAAAAuXN0c2QAAAAAAAAAAQAAAKlhdmMxAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAABAAEABIAAAASAAAAAAAAAABFUxhdmM2MC4zMS4xMDIgbGlieDI2NAAAAAAAAAAAAAAAGP//AAAAL2F2Y0MBQsAK/+EAF2dCwAqmEXsBEAAAAwAQAAADAKDxImEYAQAFaMhCMTIAAAAQcGFzcAAAAAEAAAABAAAAFGJ0cnQAAAAAAAAL4AAAC+AAAAAYc3R0cwAAAAAAAAABAAAACgAACAAAAAAUc3RzcwAAAAAAAAABAAAAAQAAABxzdHNjAAAAAAAAAAEAAAABAAAAAQAAAAEAAAA8c3RzegAAAAAAAAAAAAAACgAAApUAAAALAAAACwAAAAsAAAALAAAACwAAAAsAAAALAAAACwAAAAsAAAA4c3RjbwAAAAAAAAAKAAAGugAACVcAAAlqAAAJeQAACYwAAAmbAAAJrgAACb0AAAnQAAAJ4wAAAwV0cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAACAAAAAAAAB9AAAAAAAAAAAAAAAAEBAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAAfQAAAEAAABAAAAAAJ9bWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAAAfQAAAQoBVxAAAAAAALWhkbHIAAAAAAAAAAHNvdW4AAAAAAAAAAAAAAABTb3VuZEhhbmRsZXIAAAACKG1pbmYAAAAQc21oZAAAAAAAAAAAAAAAJGRpbmYAAAAcZHJlZgAAAAAAAAABAAAADHVybCAAAAABAAAB7HN0YmwAAAB+c3RzZAAAAAAAAAABAAAAbm1wNGEAAAAAAAAAAQAAAAAAAAAAAAEAEAAAAAAfQAAAAAAANmVzZHMAAAAAA4CAgCUAAgAEgICAF0AVAAAAAAAfQAAAAT8FgICABRWIVuUABoCAgAECAAAAFGJ0cnQAAAAAAAAfQAAAAT8AAAAgc3R0cwAAAAAAAAACAAAAEAAABAAAAAABAAACgAAAAHxzdHNjAAAAAAAAAAkAAAABAAAAAQAAAAEAAAACAAAAAgAAAAEAAAAEAAAAAQAAAAEAAAAFAAAAAgAAAAEAAAAGAAAAAQAAAAEAAAAHAAAAAgAAAAEAAAAIAAAAAQAAAAEAAAAJAAAAAgAAAAEAAAALAAAAAQAAAAEAAABYc3RzegAAAAAAAAAAAAAAEQAAABUAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAAPHN0Y28AAAAAAAAACwAABqUAAAlPAAAJYgAACXUAAAmEAAAJlwAACaYAAAm5AAAJyAAACdsAAAnuAAAAGnNncGQBAAAAcm9sbAAAAAIAAAAB//8AAAAcc2JncAAAAAByb2xsAAAAAQAAABEAAAABAAAAYnVkdGEAAABabWV0YQAAAAAAAAAhaGRscgAAAAAAAAAAbWRpcmFwcGwAAAAAAAAAAAAAAAAtaWxzdAAAACWpdG9vAAAAHWRhdGEAAAABAAAAAExhdmY2MC4xNi4xMDAAAAAIZnJlZQAAA1VtZGF03gIATGF2YzYwLjMxLjEwMgACMEAOAAACgQYF//993EXpvebZSLeWLNgg2SPu73gyNjQgLSBjb3JlIDE2NCByMzEwOCAzMWUxOWY5IC0gSC4yNjQvTVBFRy00IEFWQyBjb2RlYyAtIENvcHlsZWZ0IDIwMDMtMjAyMyAtIGh0dHA6Ly93d3cudmlkZW9sYW4ub3JnL3gyNjQuaHRtbCAtIG9wdGlvbnM6IGNhYmFjPTAgcmVmPTE2IGRlYmxvY2s9MTotMzotMyBhbmFseXNlPTB4MToweDEzMSBtZT11bWggc3VibWU9MTAgcHN5PTEgcHN5X3JkPTIuMDA6MC43MCBtaXhlZF9yZWY9MSBtZV9yYW5nZT0yNCBjaHJvbWFfbWU9MSB0cmVsbGlzPTIgOHg4ZGN0PTAgY3FtPTAgZGVhZHpvbmU9MjEsMTEgZmFzdF9wc2tpcD0xIGNocm9tYV9xcF9vZmZzZXQ9LTQgdGhyZWFkcz0xIGxvb2thaGVhZF90aHJlYWRzPTEgc2xpY2VkX3RocmVhZHM9MCBucj0wIGRlY2ltYXRlPTEgaW50ZXJsYWNlZD0wIGJsdXJheV9jb21wYXQ9MCBzdGl0Y2hhYmxlPTEgY29uc3RyYWluZWRfaW50cmE9MCBiZnJhbWVzPTAgd2VpZ2h0cD0wIGtleWludD0yNTAga2V5aW50X21pbj01IHNjZW5lY3V0PTQwIGludHJhX3JlZnJlc2g9MCByY19sb29rYWhlYWQ9NjAgcmM9Y3JmIG1idHJlZT0xIGNyZj0yMy4wIHFjb21wPTAuNjAgcXBtaW49MCBxcG1heD02OSBxcHN0ZXA9NCBpcF9yYXRpbz0xLjQwIGFxPTE6MS4yMACAAAAADGWIggL5zkxQAB/fwAEYIAcBGCAHAAAAB0GaHAXznUABGCAHARggBwAAAAdBmioBfOdQARggBwAAAAdBmjsBfOdQARggBwEYIAcAAAAHQZpJAF851AEYIAcAAAAHQZpZQF851AEYIAcBGCAHAAAAB0GaaYBfOdQBGCAHAAAAB0GaecBfOdQBGCAHARggBwAAAAdBmoiAFs51ARggBwEYIAcAAAAHQZqYkBXOdQEYIAc='
modifier = ''
ffmpeg_processes = []
ffmpeg_processes_lock = threading.Lock()
ui_queue = queue.Queue()
aria2c_processes = {}
enable_startup = False
ffmpeg_processes_closing_is_running = False
vmix_process_name = vmix_process_name.lower()
keys_add_to_hotkey = []
modifiers_add_to_hotkey = []
frame_thread_1 = None
options_backup = None
layers_keys_add_to_hotkey = []
ffmpeg_window_is_up = False
power_point_thread = None
tk_ffmpeg_window = None
tk_pdf2png_window = None
tk_fullscreen_window = None
virtual_audio_device_id = t("PLEASE_INSTALL_GSTREAMER")
systray = None
old_all_monitors = []
fullscreen_ffplay = {}
http_server_is_running = False
http_server = None
main_root = None
key_codes = {
    'backspace':0x08,'tab':0x09,'clear':0x0C,'enter':0x0D,'shift':0x10,'ctrl':0x11,'alt':0x12,'pause':0x13,'caps lock':0x14,'esc':0x1B,'space':0x20,'page up':0x21,'page down':0x22,'end':0x23,'home':0x24,'left':0x25,'up':0x26,
    'right':0x27,'down':0x28,'select':0x29,'print':0x2A,'execute':0x2B,'print screen':0x2C,'insert':0x2D,'delete':0x2E,'help':0x2F,
    '0':0x30,'1':0x31,'2':0x32,'3':0x33,'4':0x34,'5':0x35,'6':0x36,'7':0x37,'8':0x38,'9':0x39,
    'a':0x41,'b':0x42,'c':0x43,'d':0x44,'e':0x45,'f':0x46,'g':0x47,'h':0x48,'i':0x49,'j':0x4A,'k':0x4B,'l':0x4C,'m':0x4D,'n':0x4E,'o':0x4F,'p':0x50,'q':0x51,'r':0x52,'s':0x53,'t':0x54,'u':0x55,'v':0x56,'w':0x57,'x':0x58,'y':0x59,'z':0x5A,
    'left windows':0x5B,'right windows':0x5C,
    'applications':0x5D,'sleep':0x5F,
    'numpad 0':0x60,'numpad 1':0x61,'numpad 2':0x62,'numpad 3':0x63,'numpad 4':0x64,'numpad 5':0x65,'numpad 6':0x66,'numpad 7':0x67,'numpad 8':0x68,'numpad 9':0x69,
    '*':0x6A,'+':0x6B,'separator':0x6C,'numpad -':0x6D,'decimal':0x6E,'/':0x6F,
    'f1':0x70,'f2':0x71,'f3':0x72,'f4':0x73,'f5':0x74,'f6':0x75,'f7':0x76,'f8':0x77,'f9':0x78,'f10':0x79,'f11':0x7A,'f12':0x7B,'f13':0x7C,'f14':0x7D,'f15':0x7E,'f16':0x7F,'f17':0x80,'f18':0x81,'f19':0x82,'f20':0x83,'f21':0x84,'f22':0x85,'f23':0x86,'f24':0x87,
    'num lock':0x90,'scroll lock':0x91,
    'left shift':0xA0,'right shift':0xA1,'left ctrl':0xA2,'right ctrl':0xA3,
    'left alt':0xA4,'right alt':0xA5,
    'browser back':0xA6,'browser forward':0xA7,'browser refresh':0xA8,'browser stop':0xA9,'browser search key':0xAA,'browser favorites':0xAB,'browser start and home':0xAC,
    'volume mute':0xAD,'volume down':0xAE,'volume up':0xAF,
    'next track':0xB0,'previous track':0xB1,'stop media':0xB2,'play/pause media':0xB3,'select media':0xB5,'start mail':0xB4,
    'start application 1':0xB6,'start application 2':0xB7,
    'plus':0xBB,',':0xBC,'-':0xBD,'.':0xBE,'`':0xC0,'[':0xDB,'\\':0xDC,']':0xDD,'\'':0xDE,
    'ime process':0xE5,'attn':0xF6,'crsel':0xF7,'exsel':0xF8,'erase eof':0xF9,
    'play':0xFA,'zoom':0xFB,'reserved':0xFC,'pa1':0xFD,'oem clear':0xFE
}
kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
shell32 = ctypes.WinDLL('shell32', use_last_error = True)
user32 = ctypes.WinDLL('user32', use_last_error = True)
AttachThreadInput = user32.AttachThreadInput
AttachThreadInput.argtypes = [
    ctypes.wintypes.DWORD,
    ctypes.wintypes.DWORD,
    ctypes.wintypes.BOOL
]
AttachThreadInput.restype = ctypes.wintypes.BOOL

WM_DROPFILES = 0x0233
GWL_WNDPROC = -4
LRESULT = ctypes.c_ssize_t
WNDPROC_TYPE = ctypes.WINFUNCTYPE(LRESULT, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
try:
    SetWindowLongPtr = user32.SetWindowLongPtrW
    SetWindowLongPtr.restype = WNDPROC_TYPE
    SetWindowLongPtr.argtypes = [wintypes.HWND, ctypes.c_int, WNDPROC_TYPE]
except AttributeError:
    SetWindowLongPtr = user32.SetWindowLongW
    SetWindowLongPtr.restype = WNDPROC_TYPE
    SetWindowLongPtr.argtypes = [wintypes.HWND, ctypes.c_int, WNDPROC_TYPE]
user32.CallWindowProcW.restype = LRESULT
user32.CallWindowProcW.argtypes = [WNDPROC_TYPE, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
shell32.DragQueryFileW.restype = wintypes.UINT
shell32.DragQueryFileW.argtypes = [wintypes.WPARAM, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
shell32.DragFinish.restype = None
shell32.DragFinish.argtypes = [wintypes.WPARAM]
shell32.DragAcceptFiles.restype = None
shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]

GetModuleHandleW = kernel32.GetModuleHandleW
GetModuleHandleW.restype = HMODULE
GetModuleHandleW.argtypes = [LPCWSTR]

UnhookWindowsHookEx = user32.UnhookWindowsHookEx
UnhookWindowsHookEx.argtypes = [HHOOK]
UnhookWindowsHookEx.restype = BOOL

advapi32 = ctypes.WinDLL('advapi32', use_last_error=True)
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.GetConsoleWindow.restype = wintypes.HWND
kernel32.GetConsoleWindow.argtypes = []
kernel32.AttachConsole.restype = wintypes.BOOL
kernel32.AttachConsole.argtypes = [wintypes.DWORD]
kernel32.FreeConsole.restype = wintypes.BOOL
kernel32.FreeConsole.argtypes = []
kernel32.SetConsoleCtrlHandler.restype = wintypes.BOOL
kernel32.SetConsoleCtrlHandler.argtypes = [ctypes.c_void_p, wintypes.BOOL]
kernel32.GenerateConsoleCtrlEvent.restype = wintypes.BOOL
kernel32.GenerateConsoleCtrlEvent.argtypes = [wintypes.DWORD, wintypes.DWORD]
advapi32.OpenProcessToken.restype = wintypes.BOOL
advapi32.OpenProcessToken.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE)]
advapi32.GetTokenInformation.restype = wintypes.BOOL
advapi32.GetTokenInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]

GetLocaleInfoEx = ctypes.windll.kernel32.GetLocaleInfoEx
GetLocaleInfoEx.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.LPWSTR, ctypes.c_int]
GetLocaleInfoEx.restype = ctypes.c_int

class LUID(ctypes.Structure):
    _fields_ = [
        ('LowPart', wintypes.DWORD),
        ('HighPart', wintypes.LONG),
    ]

class DISPLAYCONFIG_RATIONAL(ctypes.Structure):
    _fields_ = [
        ('Numerator', wintypes.UINT),
        ('Denominator', wintypes.UINT),
    ]

class DISPLAYCONFIG_PATH_SOURCE_INFO(ctypes.Structure):
    _fields_ = [
        ('adapterId', LUID),
        ('id', wintypes.UINT),
        ('modeInfoIdx', wintypes.UINT),
        ('statusFlags', wintypes.UINT),
    ]

class DISPLAYCONFIG_PATH_TARGET_INFO(ctypes.Structure):
    _fields_ = [
        ('adapterId', LUID),
        ('id', wintypes.UINT),
        ('modeInfoIdx', wintypes.UINT),
        ('outputTechnology', wintypes.UINT),
        ('rotation', wintypes.UINT),
        ('scaling', wintypes.UINT),
        ('refreshRate', DISPLAYCONFIG_RATIONAL),
        ('scanLineOrdering', wintypes.UINT),
        ('targetAvailable', wintypes.BOOL),
        ('statusFlags', wintypes.UINT),
    ]

class DISPLAYCONFIG_PATH_INFO(ctypes.Structure):
    _fields_ = [
        ('sourceInfo', DISPLAYCONFIG_PATH_SOURCE_INFO),
        ('targetInfo', DISPLAYCONFIG_PATH_TARGET_INFO),
        ('flags', wintypes.UINT),
    ]

class DISPLAYCONFIG_2DREGION(ctypes.Structure):
    _fields_ = [('cx', wintypes.UINT), ('cy', wintypes.UINT)]

class DISPLAYCONFIG_VIDEO_SIGNAL_INFO(ctypes.Structure):
    _fields_ = [
        ('pixelRate', ctypes.c_uint64),
        ('hSyncFreq', DISPLAYCONFIG_RATIONAL),
        ('vSyncFreq', DISPLAYCONFIG_RATIONAL),
        ('activeSize', DISPLAYCONFIG_2DREGION),
        ('totalSize', DISPLAYCONFIG_2DREGION),
        ('videoStandard', wintypes.UINT),
        ('scanLineOrdering', wintypes.UINT),
    ]

class DISPLAYCONFIG_TARGET_MODE(ctypes.Structure):
    _fields_ = [('targetVideoSignalInfo', DISPLAYCONFIG_VIDEO_SIGNAL_INFO)]

class POINTL(ctypes.Structure):
    _fields_ = [('x', wintypes.LONG), ('y', wintypes.LONG)]

class DISPLAYCONFIG_SOURCE_MODE(ctypes.Structure):
    _fields_ = [
        ('width', wintypes.UINT),
        ('height', wintypes.UINT),
        ('pixelFormat', wintypes.UINT),
        ('position', POINTL),
    ]

class DISPLAYCONFIG_MODE_INFO_UNION(ctypes.Union):
    _fields_ = [
        ('targetMode', DISPLAYCONFIG_TARGET_MODE),
        ('sourceMode', DISPLAYCONFIG_SOURCE_MODE),
    ]

class DISPLAYCONFIG_MODE_INFO(ctypes.Structure):
    _fields_ = [
        ('infoType', wintypes.UINT),
        ('id', wintypes.UINT),
        ('adapterId', LUID),
        ('modeInfo', DISPLAYCONFIG_MODE_INFO_UNION),
    ]

class DISPLAYCONFIG_DEVICE_INFO_HEADER(ctypes.Structure):
    _fields_ = [
        ('type', wintypes.UINT),
        ('size', wintypes.UINT),
        ('adapterId', LUID),
        ('id', wintypes.UINT),
    ]

class DISPLAYCONFIG_TARGET_DEVICE_NAME(ctypes.Structure):
    _fields_ = [
        ('header', DISPLAYCONFIG_DEVICE_INFO_HEADER),
        ('flags', wintypes.UINT),
        ('outputTechnology', wintypes.UINT),
        ('edidManufactureId', wintypes.USHORT),
        ('edidProductCodeId', wintypes.USHORT),
        ('connectorInstance', wintypes.UINT),
        ('monitorFriendlyDeviceName', wintypes.WCHAR * 64),
        ('monitorDevicePath', wintypes.WCHAR * 128),
    ]

ULONG_PTR = ctypes.c_size_t
class KBDLLHOOKSTRUCT(Structure):
    _fields_ = [("vkCode", DWORD),
                ("scanCode", DWORD),
                ("flags", DWORD),
                ("time", DWORD),
                ("dwExtraInfo", ULONG_PTR)]

LowLevelKeyboardProc = ctypes.WINFUNCTYPE(LRESULT, c_int, WPARAM, POINTER(KBDLLHOOKSTRUCT))
user32.SetWindowsHookExW.restype = HHOOK
user32.SetWindowsHookExW.argtypes = [c_int, LowLevelKeyboardProc, wintypes.HINSTANCE, DWORD]
user32.CallNextHookEx.restype = LRESULT
user32.CallNextHookEx.argtypes = [HHOOK, c_int, WPARAM, ctypes.c_void_p]

modifier_normalizer = {
    0xA0: 0x10, 0xA1: 0x10,
    0xA2: 0x11, 0xA3: 0x11,
    0xA4: 0x12, 0xA5: 0x12
}

registered_keys_combination = {}
registered_individual_keys = set()
keys_currently_pressed = set()

lock = threading.Lock()
keypress_callback = None

def run_on_ui(func, *args, **kwargs):
    ui_queue.put((func, args, kwargs))

def process_ui_queue():
    main_root.after(30, process_ui_queue)
    while True:
        try:
            func, args, kwargs = ui_queue.get_nowait()
        except queue.Empty:
            break
        try:
            func(*args, **kwargs)
        except Exception:
            traceback.print_exc()

def ui(func, *args):
    return lambda: run_on_ui(func, *args)

def in_thread(func, *args):
    return lambda: threading.Thread(target=func, args=args, daemon=True).start()

def is_main_thread():
    return threading.current_thread() is threading.main_thread()

def refresh_path():
    paths = []
    with suppress(Exception):
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'System\CurrentControlSet\Control\Session Manager\Environment', 0, winreg.KEY_READ) as key:
            paths.extend(os.path.expandvars(winreg.QueryValueEx(key, 'Path')[0]).split(';'))
    with suppress(Exception):
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Environment', 0, winreg.KEY_READ) as key:
            paths.extend(os.path.expandvars(winreg.QueryValueEx(key, 'Path')[0]).split(';'))
    paths.extend(os.environ.get('PATH', '').split(';'))
    seen = set()
    merged = []
    for path in paths:
        path = path.strip()
        if path and path.lower() not in seen:
            seen.add(path.lower())
            merged.append(path)
    os.environ['PATH'] = ';'.join(merged)

def console_python():
    folder, name = os.path.split(sys.executable)
    if name.lower() == 'pythonw.exe':
        candidate = os.path.join(folder, 'python.exe')
        if os.path.exists(candidate):
            return candidate
    return sys.executable

def pip_command():
    if IS_FROZEN:
        return ['pip']
    return [console_python(), '-m', 'pip']

def restart_application(extra_args=()):
    if IS_EXE:
        args = [app_exe_path(), *extra_args]
    else:
        args = [sys.executable, os.path.abspath(sys.argv[0]), *extra_args]
    env = os.environ.copy()
    if IS_FROZEN:
        env['PYINSTALLER_RESET_ENVIRONMENT'] = '1'
        for key in list(env):
            if key.startswith(('_PYI_', '_MEIPASS')):
                del env[key]
    os.execve(args[0], [subprocess.list2cmdline([str(arg)]) for arg in args], env)

def is_process_elevated(pid):
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    TOKEN_QUERY = 0x0008
    TOKEN_ELEVATION = 20
    h_process = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_process:
        return True
    try:
        h_token = wintypes.HANDLE()
        if not advapi32.OpenProcessToken(h_process, TOKEN_QUERY, ctypes.byref(h_token)):
            return True
        try:
            elevation = wintypes.DWORD()
            size = wintypes.DWORD()
            if not advapi32.GetTokenInformation(h_token, TOKEN_ELEVATION, ctypes.byref(elevation), ctypes.sizeof(elevation), ctypes.byref(size)):
                return False
            return bool(elevation.value)
        finally:
            kernel32.CloseHandle(h_token)
    finally:
        kernel32.CloseHandle(h_process)

try:
    running_as_admin = bool(shell.IsUserAnAdmin())
except Exception:
    running_as_admin = False

def foreground_blocks_injection(hwnd=None):
    if running_as_admin:
        return False
    try:
        if hwnd is None:
            hwnd = win32gui.GetForegroundWindow()
        if not hwnd:
            return False
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        return is_process_elevated(pid)
    except Exception:
        return False

def get_foreground_process_name():
    with suppress(Exception):
        return psutil.Process(win32process.GetWindowThreadProcessId(win32gui.GetForegroundWindow())[1]).name().lower()
    return ''

########################################Globals section########################################################################################################################################################################
# Based on ChecklistCombobox by hatfullr
# Original repository: https://github.com/hatfullr/ChecklistCombobox
class ChecklistCombobox(ttk.Combobox):
    def update_values(self, values):
        self.values = values if values is not None else []
        if not isinstance(self.values, (list, tuple)):
            self.values = list(self.values)

        # 2. Safely update parent ttk.Combobox values without triggering custom_configure recursion
        ttk.Combobox.configure(self, values=self.values)
        self.tk.eval('ttk::combobox::ConfigureListbox %s' % (self))

        # 3. Reset and rebuild checkbuttons
        self.checkbuttons = []
        self.variables = []
        self.selection = None
        if len(self.values) > 0:
            self.create_checkbuttons()



        ### Initialize
        

        # Reset popdown geometry and position state
        self.last_clicked_button = None
        self.autoscrolling = False
        self.mouse_has_entered_popdown = False
        self.afterId = None
        self.b1_motion_entered_popdown = False

        self.configure_popdown()

        self.topbutton = 0
        display_height = self.cget('height') or 10

        if len(self.values) > display_height:
            self.bottombutton = display_height - 1
        else:
            self.bottombutton = max(0, len(self.checkbuttons) - 1)
            
    def __init__(self,master=None,**kw):
        values = kw.pop('values',None)
        if values is None: values = []
        if not isinstance(values,(list,tuple,array)): values = list(values)
        # Create the Combobox
        ttk.Combobox.__init__(self,master,values=values)
        self.tk.eval('ttk::combobox::ConfigureListbox %s' % (self)) # This updates the listbox in the popdown
        
        # Break the Combobox down into its constituent parts
        self.popdown = tk.Toplevel()
        self.popdown.withdraw()
        self.popdown._w = '%s.popdown' % (self)
        self.popdown_frame = tk.Frame()
        self.popdown_frame._w = '%s.popdown.f' % (self)
        self.listbox = tk.Listbox()
        self.listbox._w = '%s.popdown.f.l' % (self)
        self.scrollbar = tk.Scrollbar()
        self.scrollbar_repeatdelay = self.scrollbar.cget('repeatdelay')
        self.scrollbar_repeatinterval = self.scrollbar.cget('repeatinterval')
        self.scrollbar._w = '%s.popdown.f.sb' % (self)
        
        # Create the checkbuttons
        self.canvas_frame = tk.Frame(self.popdown_frame) # Frame in front of canvas for borders
        self.canvas = tk.Canvas(self.canvas_frame) # Canvas for scrolling
        self.checkbutton_frame = tk.Frame(self.canvas) # Checkbutton container
        ### Grid the widgets
        self.checkbutton_frame.grid_propagate(0)
        self.checkbutton_frame.columnconfigure(0, weight=1)
        self.canvas_frame.grid_propagate(0)
        self.canvas_frame.columnconfigure(0, weight=1)

        self.canvas.grid(row=0, column=0, sticky='news')
        self.checkbutton_frame.grid(row=0, column=0, sticky='news')
        self.canvas.create_window((0, 0), window=self.checkbutton_frame, anchor='nw')
        self.canvas_frame.grid(row=0, column=0, padx=1, pady=1, sticky='news')
        self.listbox.configure(yscrollcommand='')  # Break connection between listbox and scrollbar
        self.update_values(values)
        self.configure(**kw) # Do initial configuration
        
        ### Create keybindings
        self.listbox.bind("<Down>",self.on_down) # Down arrow
        self.listbox.bind("<Up>",self.on_up) # Up arrow
        self.listbox.bind("<Prior>",lambda event: self.scroll(event,amount=-1,units='pages')) # PageUp
        self.listbox.bind("<Next>",lambda event: self.scroll(event,amount=1,units='pages')) # PageDown
        self.listbox.bind("<Control-Home>",lambda event: self.select(self.checkbuttons[0]))
        self.listbox.bind("<Control-End>",lambda event: self.select(self.checkbuttons[-1]))
        self.listbox.bind("<KeyPress-Return>",self.on_carraige_return) # Enter
        self.listbox.bind("<Motion>",self.do_nothing) # Mouse motions
        self.listbox.bind("<KeyPress-Tab>",self.on_lb_tab) # Tab
        self.listbox.bind("<<PrevWindow>>",self.on_lb_prevwindow) # Relates to the Tab key
        self.listbox.bind("<MouseWheel>",self.do_nothing)
        self.bind("<MouseWheel>",self.do_nothing) # MouseWheel on Entry widget in this case is nonsensical
        if self.tk.eval('if {[tk windowingsystem] eq "x11"} {expr {1}} else {expr {0}}'):
            self.bind("<ButtonPress-4>",self.do_nothing)
            self.bind("<ButtonPress-5>",self.do_nothing)
        self.popdown.bind("<MouseWheel>",self.on_popdown_mousewheel)
        self.bind("<ButtonPress-1>",lambda event: self.popdown.focus_set()) # Don't let the focus get set on the entry widget before mapping, to avoid "flickering"
        #self.listbox.bind("<Map>",self.configure_popdown) # When the listbox is mapped, reconfigure the popdown
        self.popdown_frame.bind("<Configure>",self.configure_popdown)
        #self.popdown_frame.bind("<Map>",self.scroll_to_last_clicked_button)
        self.popdown.bind("<Unmap>",self.popdown_unmap)
        self.bind("<FocusOut>",self.popdown_unmap)
        
        self.popdown.bind("<Motion>",self.on_motion)
        self.popdown.bind("<B1-Motion>",self.on_b1_motion)

        
    def __getattribute__(self,attr):
        # Custom configure function
        if attr == 'configure' or attr == 'config':
            return self.custom_configure
        return super(ChecklistCombobox,self).__getattribute__(attr)

    def custom_configure(self, cnf=None, **kw):
        # Intercept the values property update
        values_updated = False
        if 'values' in kw:
            self.values = kw.pop('values')
            if not isinstance(self.values, (list, tuple)):
                self.values = list(self.values)
            self.create_checkbuttons()
            values_updated = True

        # Setup defaults for checkbutton color configurations
        self.checkbutton_selected_background = kw.get(
            'checkbutton_selected_background',
            [self.listbox.cget('selectbackground')] * len(self.checkbuttons)
        )
        self.checkbutton_selected_foreground = kw.get(
            'checkbutton_selected_foreground',
            [self.listbox.cget('selectforeground')] * len(self.checkbuttons)
        )
        self.checkbutton_selected_selectcolor = kw.get(
            'checkbutton_selected_selectcolor',
            self.checkbutton_selected_background
        )
        self.checkbutton_selected_activebackground = kw.get(
            'checkbutton_selected_activebackground',
            self.checkbutton_selected_background
        )
        self.checkbutton_selected_activeforeground = kw.get(
            'checkbutton_selected_activeforeground',
            self.checkbutton_selected_foreground
        )

        kw['popdown_bg'] = kw.get('popdown_bg', kw.get('popdown_background', self.listbox.cget('background')))
        kw['popdown_background'] = kw['popdown_bg']
        kw['popdown_highlightthickness'] = kw.get('popdown_highlightthickness', 0)
        kw['popdown_highlightbackground'] = kw.get('popdown_highlightbackground', self.listbox.cget('highlightbackground'))
        kw['canvas_bg'] = kw.get('canvas_bg', kw['popdown_bg'])
        kw['canvas_background'] = kw['canvas_bg']
        kw['canvas_highlightthickness'] = kw.get('canvas_highlightthickness', 0)
        kw['canvas_yscrollcommand'] = kw.get('canvas_yscrollcommand', self.scrollbar.set)
        kw['canvas_frame_highlightthickness'] = kw.get('canvas_frame_highlightthickness', 1)
        kw['canvas_frame_highlightbackground'] = kw.get('canvas_frame_highlightbackground', kw['popdown_bg'])
        kw['scrollbar_command'] = kw.get('scrollbar_command', self.canvas.yview)

        kw['checkbutton_text'] = kw.get('checkbutton_text')
        if self.values:
            kw['checkbutton_text'] = self.values

        kw['checkbutton_font'] = Font(family='Segoe UI', size=12, weight='bold')
        kw['checkbutton_anchor'] = kw.get('checkbutton_anchor', 'w')
        kw['checkbutton_bd'] = kw.get('checkbutton_bd', 0)
        kw['checkbutton_highlightthickness'] = kw.get('checkbutton_highlightthickness', 0)
        kw['checkbutton_padx'] = 5
        kw['checkbutton_pady'] = 0
        kw['checkbutton_bg'] = '#2d2d2d'
        kw['checkbutton_fg'] = '#ffffff'
        kw['checkbutton_background'] = '#2d2d2d'
        kw['checkbutton_foreground'] = '#ffffff'
        kw['checkbutton_variable'] = kw.get('checkbutton_variable', self.variables)
        kw['checkbutton_overrelief'] = kw.get('checkbutton_overrelief', 'flat')
        kw['checkbutton_activebackground'] = '#2d2d2d'
        kw['checkbutton_activeforeground'] = '#ffffff'
        kw['checkbutton_selectcolor'] = '#2d2d2d'
        
        popdown_kw, popdown_frame_kw, scrollbar_kw = {}, {}, {}
        canvas_kw, canvas_frame_kw, checkbutton_frame_kw = {}, {}, {}
        checkbutton_kw, checkbutton_selected_kw, combobox_kw = {}, {}, {}

        for key, value in kw.items():
            keysplit = key.split("_")
            if keysplit[0] == 'checkbutton':
                if keysplit[1] == 'frame':
                    checkbutton_frame_kw["".join(keysplit[2:])] = value
                if self.checkbuttons:
                    if keysplit[1] == 'selected':
                        checkbutton_selected_kw["".join(keysplit[2:])] = value
                    else:
                        checkbutton_kw["".join(keysplit[1:])] = value
            elif keysplit[0] == 'popdown':
                if keysplit[1] == 'frame':
                    popdown_frame_kw["".join(keysplit[2:])] = value
                else:
                    popdown_kw["".join(keysplit[1:])] = value
            elif keysplit[0] == 'canvas':
                if keysplit[1] == 'frame':
                    canvas_frame_kw["".join(keysplit[2:])] = value
                else:
                    canvas_kw["".join(keysplit[1:])] = value
            elif keysplit[0] == 'scrollbar':
                scrollbar_kw["".join(keysplit[1:])] = value
            else:
                combobox_kw[key] = value

        # Apply attributes to underlying components
        if combobox_kw:
            self._configure('configure', cnf, combobox_kw)
        self.popdown.configure(**popdown_kw)
        self.popdown_frame.configure(**popdown_frame_kw)
        self.scrollbar.configure(**scrollbar_kw)
        self.canvas.configure(**canvas_kw)
        self.canvas_frame.configure(**canvas_frame_kw)
        self.checkbutton_frame.configure(**checkbutton_frame_kw)

        for i, button in enumerate(self.checkbuttons):
            my_kw = {}
            for key, value in checkbutton_kw.items():
                if isinstance(value, (list, tuple)):
                    my_kw[key] = value[i]
                else:
                    my_kw[key] = value
            button.configure(**my_kw)
        # Force recalculation of popdown geometry when values change dynamically
        if values_updated:
            self.after_idle(self.configure_popdown)

    def current(self,newindex=None):
        # We need to modify this function to work in an expected fashion for this widget
        # "If newindex is specified, sets the combobox value to the element position 
        # newindex. Otherwise, returns the index of the current value or -1 if the current 
        # value is not in the values list."
        # We will allow newindex to be an array-like object
        if newindex is not None: # Check all the checkbuttons in newindex
            if isinstance(newindex,(list,tuple,array)):
                for i in newindex:
                    self.checkbuttons[i].event_generate("<ButtonRelease-1>")
            else:
                self.checkbuttons[newindex].event_generate("<ButtonRelease-1>")
        else:
            retarr = self.get()
            if len(retarr) == 0:
                return -1
            elif len(retarr) == 1:
                if retarr[0] == '':
                    return -1
                else:
                    return self.cget('values').index(retarr[0])
            else:
                return [self.cget('values').index(i) for i in self.get()]
    def get(self):
        # Normally this returns the current value of the Combobox. However, we should
        # return a list of the values associated with the checked Checkboxes instead.
        # These are always stored in the Entry widget text anyway.
        all_text = [b.cget('text') for b,v in zip(self.checkbuttons,self.variables) if v.get() == 1]
        if len(all_text) > 0:
            return all_text
        else:
            return []
            
    def set(self,value):
        # Normally this sets the text in the Combobox to "value". We will now allow the
        # user to pass in an array-like variable for "value", and we will activate all
        # checkbuttons that are in "value". Also will select the last item in "value".
        if isinstance(value,(list,tuple,array)):
            # First, find all the buttons that are to be set
            check = [str(v) for v in value]
            idx = -1
            my_button = None
            for button in self.checkbuttons:
                if button.cget('text') in check:
                    button.select()
                    if check.index(button.cget('text')) > idx:
                        idx = check.index(button.cget('text'))
                        my_button = button
                else:
                    button.deselect()
            if my_button is not None and not self.popdown.winfo_ismapped():
                self.select(my_button)
                self.last_clicked_button = my_button
            return super(ChecklistCombobox,self).set(", ".join(value))
        else:
            return super(ChecklistCombobox,self).set(value)
            
    def select(self,button):
        if button not in self.checkbuttons: return
        if self.selection is not None and button == self.checkbuttons[self.selection]: return
        idx = self.checkbuttons.index(button)
        # Unhighlight the previously selected button
        if self.selection is not None:
            self.checkbuttons[self.selection].configure(**self.previous_button_kw)
        self.previous_button_kw = {}
        for key in button.keys():
            self.previous_button_kw[key] = button.cget(key)
        # Highlight the newly selected button
        button.configure(bg='#505050',
                fg='#ffffff',
                selectcolor='#505050',
                activebackground='#505050',
                activeforeground='#ffffff')
        self.selection = self.checkbuttons.index(button)
        
        # Scroll if needed when making the new selection
        visible_bottom = self.canvas.winfo_height()-self.checkbutton_frame.winfo_y()
        visible_top = -self.checkbutton_frame.winfo_y()
        button_height = button.winfo_height()
        button_y0 = button.winfo_y()
        button_y1 = button_y0+button_height
        if button_y1 > visible_bottom:
            self.scroll(amount=int((button_y1-visible_bottom)/button_height))
        elif button_y0 < visible_top:
            self.scroll(amount=-int((visible_top-button_y0)/button_height))

    def create_checkbuttons(self):
        # Fix typo: reference self.values instead of values
        if len(self.values) < len(self.checkbuttons):
            for button in self.checkbuttons[len(self.values):]:
                button.destroy()
            self.checkbuttons = self.checkbuttons[:len(self.values)]
            self.variables = self.variables[:len(self.values)]
        else:
            # Create new checkbuttons and IntVar variables
            for i in range(len(self.checkbuttons), len(self.values)):
                var = tk.IntVar()
                btn = tk.Checkbutton(self.checkbutton_frame, variable=var)
                # Bind events once upon instantiation
                btn.bind("<ButtonRelease-1>", self.on_checkbutton_click_release)
                btn.bind("<Button-1>", self.on_checkbutton_click_press)
                
                self.checkbuttons.append(btn)
                self.variables.append(var)
        
        # Update button text, variables, and positions
        for i, button in enumerate(self.checkbuttons):
            button.configure(text=self.values[i], variable=self.variables[i])
            button.grid(row=i, column=0, sticky='news')

        self.configure()
        
        if self.checkbuttons and self.selection is not None:
            self.previous_button_kw = {}
            for key in self.checkbuttons[self.selection].keys():
                self.previous_button_kw[key] = self.checkbuttons[self.selection].cget(key)
            # Select the button
            self.checkbuttons[self.selection].configure(bg='#530808',
                fg='#ffffff',
                selectcolor='#530808',
                activebackground='#530808',
                activeforeground='#ffffff')
        
    def scrollbar_autoscroll_down(self):
        self.scroll(amount=1)
        self.update()
        self.afterId = self.after(self.scrollbar_repeatinterval,self.scrollbar_autoscroll_down)
    def scrollbar_autoscroll_up(self):
        self.scroll(amount=-1)
        self.update()
        self.afterId = self.after(self.scrollbar_repeatinterval,self.scrollbar_autoscroll_up)
    def on_popdown_mousewheel(self,event):
        # The values for how much to scroll by come from the Listbox tcl source code.
        if event.num == 4: # They say this is for Linux machines
            self.scroll(event,amount=-5)
        elif event.num == 5: # They say this is for Linux machines
            self.scroll(event,amount=5)
        elif event.delta == 120:
            self.scroll(event,amount=-4)
        elif event.delta == -120:
            self.scroll(event,amount=4)
        return "break"
    def scroll(self,event=None,amount=1,units='units'):
        if len(self.cget('values')) > self.cget('height'): # If there is a scrollbar

            return self.canvas.yview_scroll(amount,units)
    def on_down(self,event=None):
        if self.selection is None:
            self.select(self.checkbuttons[self.topbutton])
        elif self.selection < len(self.checkbuttons)-1:
            self.select(self.checkbuttons[self.selection+1])
        return "break"
    def on_up(self,event=None):
        if self.selection is None:
            self.select(self.checkbuttons[self.bottombutton])
        elif self.selection > 0:
            self.select(self.checkbuttons[self.selection-1])
        return "break"
    
    
    ### Key bindings
    def do_nothing(self,*args,**kwargs): return "break"
    def on_lb_tab(self,event):
        self.on_checkbutton_click_release(event) # Simulate the pressing of the currently selected button
        self.tk.eval('set newFocus [tk_focusNext %s] \n\
        if {$newFocus ne ""} {\n\
        ttk::combobox::Unpost %s \n\
        update \n\
        ttk::traverseTo $newFocus \n\
        }' % (self,self))
        return "break"
    def on_lb_prevwindow(self,event):
        self.on_checkbutton_click_release(event) # Simulate the pressing of the currently selected button
        self.tk.eval('set newFocus [tk_focusPrev %s] \n\
        if {$newFocus ne ""} {\n\
        ttk::combobox::Unpost %s \n\
        update \n\
        ttk::traverseTo $newFocus \n\
        }' % (self,self))
        return "break"
    def on_carraige_return(self,event):
        if self.selection is not None:
            self.checkbuttons[self.selection].event_generate("<ButtonRelease-1>")
        return "break"
    def on_motion(self,event):
        if event.widget in [str(b) for b in self.checkbuttons]: # It was a button
            for button in self.checkbuttons: # Check all the buttons to see if we are inside one
                y0 = button.winfo_rooty()
                y1 = y0+button.winfo_height()
                if y0 < event.y_root and event.y_root < y1:
                    self.select(button)
    def on_b1_motion(self,event):
        y = event.y_root - self.popdown.winfo_rooty()
        x = event.x_root - self.popdown.winfo_rootx()
        if not self.b1_motion_entered_popdown:
            if y < self.popdown.winfo_height() and y >= 0 and \
               x < self.popdown.winfo_width()  and x >= 0:
                self.b1_motion_entered_popdown = True
        if self.b1_motion_entered_popdown:
            if y >= self.popdown.winfo_height() and self.scrollbar.get()[1] != 1.:
                if not self.autoscrolling:
                    self.autoscrolling = True
                    self.autoscan('down')
            elif y < 0  and self.scrollbar.get()[0] != 0.:
                if not self.autoscrolling:
                    self.autoscrolling = True
                    self.autoscan('up')
            else:
                self.cancel_autoscan()
                self.on_motion(event)
    def autoscan(self,direction):
        if not self.autoscrolling: return
        cy0 = self.canvas.winfo_rooty()
        if direction == 'down':
            if self.scrollbar.get()[1] == 1.:
                self.cancel_autoscan()
                return
            # Select the button beneath the last one visible if possible
            cy1 = cy0+self.canvas.winfo_height()
            for i,button in enumerate(self.checkbuttons):
                by1 = button.winfo_rooty()+button.winfo_height()
                if by1-cy1==0 and i < len(self.checkbuttons)-1:
                    self.select(self.checkbuttons[i+1])
        elif direction == 'up':
            if self.scrollbar.get()[0] == 0.:
                self.cancel_autoscan()
                return
            for i,button in enumerate(self.checkbuttons):
                by0 = button.winfo_rooty()
                if by0-cy0==0 and i > 0:
                    self.select(self.checkbuttons[i-1])
        else:
            raise ValueError("'direction' must be either 'up' or 'down'")
        self.afterId = self.after(50,lambda direction=direction: self.autoscan(direction))
    def cancel_autoscan(self,event=None):
        self.autoscrolling = False
        if self.afterId is not None:
            self.afterId = self.after_cancel(self.afterId)
    def on_checkbutton_click_press(self,event):
        buttons = [b._w for b in self.checkbuttons]
        button = self.checkbuttons[buttons.index(event.widget)]
        self.select(button)
    def on_checkbutton_click_release(self,event):
        self.cancel_autoscan()
        button = self.checkbuttons[self.selection]
        variable = self.variables[self.selection]
        if variable.get() == 0:
            button.select()
            self.last_clicked_button = button
            self.event_generate("<<ComboboxSelected>>",when='mark')
        else:
            button.deselect()
        all_text = [b.cget('text') for b,v in zip(self.checkbuttons,self.variables) if v.get() == 1]
        self.set(all_text)
        self.selection_range(0,'end')
        self.icursor('end')
        return "break"
        
    def configure_popdown(self, event=None):
        # Set the dimensions of the widgets in the popdown list such that the default Listbox
        # is entirely covered up.
        self.canvas.update_idletasks()
        self.checkbutton_frame.update_idletasks()

        borders = [
            self.popdown.cget('highlightthickness'),
            self.checkbutton_frame.cget('highlightthickness'),
            self.canvas_frame.cget('highlightthickness'),
        ]
        visible_height = 0
        total_height = 0

        # Use len(self.checkbuttons) instead of self.cget('values') to avoid sync bugs
        num_items = len(self.checkbuttons)
        display_limit = self.cget('height')

        for i, button in enumerate(self.checkbuttons):
            # winfo_reqheight() gets the correct height even when unmapped/hidden
            bheight = button.winfo_reqheight()
            if i < display_limit:
                visible_height += bheight
            total_height += bheight

        w = self.winfo_width() or self.canvas.winfo_width()
        self.canvas.config(height=visible_height + 2 * borders[1])
        self.checkbutton_frame.config(height=total_height + 2 * borders[1], width=w)
        self.canvas_frame.config(height=visible_height + 2 * sum(borders[1:3]))

        if num_items > display_limit and num_items > 0:  # If we will have a scrollbar
            self.canvas.config(scrollregion=(0, 0, w, total_height))
            self.canvas.config(yscrollincrement=total_height / float(num_items))
            self.canvas_frame.grid_configure(padx=(1, 0))
            if not self.get():
                self.last_clicked_button = self.checkbuttons[0]
                self.canvas.yview_moveto(0.0)
            self.b1_motion_entered_popdown = False
        else:
            self.canvas.config(scrollregion=(0, 0, w, total_height))
            self.canvas_frame.grid_configure(padx=1)

        # Update popdown window height directly
        popdown_height = visible_height + 2 * sum(borders[1:3])
        if hasattr(self, 'popdown') and self.popdown.winfo_exists():
            self.popdown.geometry(f"{w}x{popdown_height}")


    def popdown_unmap(self, event):
        if event.widget != self.popdown._w:
            return  # Only if the widget is the popdown
        self.autoscrolling = False
        self.mouse_has_entered_popdown = False

    def scroll_to_last_clicked_button(self,event):
        # It depends on how far away our current view is from the last clicked button.
        # If in our view, the last clicked button is above the view and the top button 
        # is > 2 buttons away, the view must be centered on the last clicked button. 
        # Otherwise, the view is made such that the last clicked button appears at the
        # top. Same, but reversed if the last clicked button is below the view.
        if event.widget != self.popdown_frame._w: return # Only if the widget is the popdown_frame
        if not self.scrollbar.winfo_ismapped(): return # Only if the scrollbar is mapped
        button = self.last_clicked_button
        visible_height = self.canvas.winfo_height()
        total_height = self.checkbutton_frame.winfo_height()
        by0 = button.winfo_y()
        by1 = by0 + button.winfo_height()
        y0 = self.canvas.winfo_rooty()
        y1 = y0 + visible_height
        topbutton = None
        bottombutton = None
        for b in self.checkbuttons:
            if b.winfo_rooty() - y0 == 0:
                topbutton = b
            if b.winfo_rooty() + b.winfo_height() == y1:
                bottombutton = b
        if topbutton is None or bottombutton is None:
            raise Exception("Something went wrong when trying to figure out where the top and bottom buttons in the view are. Perhaps this is a problem with border thicknesses?")
        
        dt = self.checkbuttons.index(button) - self.checkbuttons.index(topbutton)
        db = self.checkbuttons.index(bottombutton) - self.checkbuttons.index(button)
        if dt >= 0 and db < 0: # Gotta scroll the view down
            if db >= -2: # If the bottom button is > 2 buttons away from the last clicked button
                # Scroll the view to place the last clicked button at the bottom of the view
                self.canvas.yview_moveto((by1-visible_height)/total_height)
            else: # Scroll the view to center the last clicked button
                self.canvas.yview_moveto((by1 - 0.5*visible_height)/total_height)
        elif dt < 0 and db >= 0: # Gotta scroll the view up
            if dt >= -2: # If the top button is > 2 buttons away from the last clicked button
                # Scroll the view to place the last clicked button at the top of the view
                self.canvas.yview_moveto(by0/total_height)
            else: # Scroll the view to center the last clicked button
                self.canvas.yview_moveto((by1 - 0.5*visible_height)/total_height)
        # Otherwise, don't do anything
        # Select the last clicked button
        self.select(button)
        
class right_click_menu:
    def __init__(self, e):
        widget = e.widget
        commands = ['Cut', 'Copy', 'Paste']
        if isinstance(widget, tk.Entry) or isinstance(widget, tk.Text):
            commands.append('Select All')
        menu = tk.Menu(None, tearoff=0, takefocus=0)

        for txt in commands:
            if txt == 'Select All':
                menu.add_separator()
            menu.add_command(label=txt, command=lambda e=e, txt=txt: self.click_command(e, txt))

        menu.tk_popup(e.x_root, e.y_root, entry='0')

    def click_command(self, e, cmd):
        widget = e.widget
        if cmd == 'Select All':
            if isinstance(widget, tk.Entry):
                widget.select_range(0, tk.END)
                widget.icursor(tk.END)
            elif isinstance(widget, tk.Text):
                widget.tag_add('sel', '1.0', 'end')
        else:
            widget.event_generate(f'<<{cmd}>>')
                
def clean_hotkey_string(keys_str):
    if len(keys_str) == 1:
        return 'plus' if keys_str == '+' else keys_str
    if keys_str.startswith('+'):
        return keys_str.replace('++', 'plus+')
    return keys_str.replace('+++', '+plus+').replace('++', '+plus')

def parse_to_keycode_tuple(keys_str):
    cleaned = clean_hotkey_string(keys_str)
    parts = cleaned.lower().split('+')
    codes = []
    for part in parts:
        if part not in key_codes:
            CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=f'{t("The key symbol")} "{part}" {t("is invalid.")}')
            return False,None
        code = key_codes[part]
        codes.append(modifier_normalizer.get(code, code))
    return True,tuple(sorted(list(set(codes))))
        
def add_hotkey(keys, on_keys_press, args=(), suppress=False, repeat=False):
    if not keys or not isinstance(keys, str):
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Hotkey definitions must be a valid non-empty string.'))
        return
    if not callable(on_keys_press):
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('The callback argument must be a callable execution target.'))
        return
    if not isinstance(args, tuple):
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('The "args" parameter must be wrapped in a tuple. Example: args=("value",)'))
        return
        
    result, combo_tuple = parse_to_keycode_tuple(keys)
    if result == False:
        return
    with lock:
        registered_keys_combination[combo_tuple] = {
            'callback': on_keys_press,
            'args': args,
            'suppress': suppress,
            'repeat': repeat
        }
        for code in combo_tuple:
            registered_individual_keys.add(code)

def remove_hotkey(keys):
    if not keys:
        return
    with suppress(Exception):
        result, combo_tuple = parse_to_keycode_tuple(keys)
        if not result:
            return
        with lock:
            if combo_tuple in registered_keys_combination:
                del registered_keys_combination[combo_tuple]
                
                registered_individual_keys.clear()
                for active_combo in registered_keys_combination.keys():
                    for code in active_combo:
                        registered_individual_keys.add(code)
            
def start_intercept_thread():
    global keypress_callback

    def keyboard_handler(nCode, wParam, lParam):
        WM_KEYDOWN = 0x0100
        WM_KEYUP = 0x0101
        WM_SYSKEYDOWN = 0x0104
        WM_SYSKEYUP = 0x0105
        
        suppress_signal = False

        if nCode >= 0:
            raw_vk = lParam.contents.vkCode
            normalized_vk = modifier_normalizer.get(raw_vk, raw_vk)
            with suppress(Exception):
                with lock:
                    if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                        is_new_press = normalized_vk not in keys_currently_pressed
                        keys_currently_pressed.add(normalized_vk)
                        
                        if normalized_vk in registered_individual_keys:
                            current_combo = tuple(sorted(list(keys_currently_pressed)))
                            if current_combo in registered_keys_combination:
                                meta = registered_keys_combination[current_combo]
                                if is_new_press or meta['repeat']:
                                    threading.Thread(target=meta['callback'], args=meta['args'], daemon=True).start()
                                should_suppress = meta['suppress']
                                if callable(should_suppress):
                                    should_suppress = should_suppress(*meta['args'])
                                if should_suppress:
                                    suppress_signal = True

                    elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                        keys_currently_pressed.discard(normalized_vk)
        if suppress_signal:
            return 1
        return user32.CallNextHookEx(None, nCode, wParam, lParam)

    keypress_callback = LowLevelKeyboardProc(keyboard_handler)
    handle = GetModuleHandleW(None)
    keyboard_hook = user32.SetWindowsHookExW(13, keypress_callback, handle, 0)
    atexit.register(user32.UnhookWindowsHookEx, keyboard_hook)

    msg = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

def get_windows_path(directory):
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, 
            r'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders'
        )
        path, _ = winreg.QueryValueEx(key, directory)
        winreg.CloseKey(key)
        
        return winreg.ExpandEnvironmentStrings(path)
    except:
        return None
        
def make_lparam(vk, scan_code, extended=False, previous_state=0, transition=0):
    repeat_count = 1
    extended_bit = 1 if extended else 0
    lparam = (
        (repeat_count & 0xFFFF) |
        ((scan_code & 0xFF) << 16) |
        (extended_bit << 24) |
        (previous_state << 30) |
        (transition << 31)
    )
    return lparam
    
def on_systray_click_exit(tray, item):
    tray.stop()
    cleanup()

class power_point_thread_class(threading.Thread):
    def __init__(self):
        super().__init__()
        self._stop_event = threading.Event()

    def run(self):
        while not self._stop_event.is_set():
            try:
                time.sleep(0.8)
                
                windows = []
                windows = get_windows_by_process(vmix_process_name)
                if len(windows)==0:
                    time.sleep(1)
                    continue
                
                page = f'http://127.0.0.1:{str(vmix_port)}/api/'
                try:
                    response = requests.get(page, timeout=0.2)
                except:
                    continue
                xmlDoc = ET.fromstring(response.text)
                activeNode = xmlDoc.find('./active')

                if activeNode is None or not activeNode.text:
                    continue

                inputNode = xmlDoc.find(f'./inputs/input[@number=\'{activeNode.text}\']')
                if inputNode is None:
                    continue
                else:
                    active_type = (inputNode.get('type') or '').lower()
                    pause_types = ['powerpoint', 'photos']
                    if (active_type in pause_types):
                        send = f'http://127.0.0.1:{str(vmix_port)}/api/?Function=pause&input={activeNode.text}'
                        try:
                            response = requests.get(send, timeout=0.2)
                        except:
                            continue
                    for overlayNode in inputNode.findall('overlay'):
                        overlay_node = xmlDoc.find(f'./inputs/input[@key=\'{overlayNode.get("key")}\']')
                        if overlay_node is None:
                            continue
                        overlay_type = (overlay_node.get('type') or '').lower()
                        if (overlay_type in pause_types):
                            send = f'http://127.0.0.1:{str(vmix_port)}/api/?Function=pause&input={overlay_node.get("number")}'
                            try:
                                response = requests.get(send, timeout=0.2)
                            except:
                                continue
            except:
                time.sleep(0.5)
                continue
    def stop(self):
        self._stop_event.set()

    
def on_systray_click_disable_powerpoint_play():
    global menu_settings
    global power_point_thread
    menu_settings['enable_auto_powerpoint_pause'] = not menu_settings['enable_auto_powerpoint_pause']
    if menu_settings['enable_auto_powerpoint_pause']:
        power_point_thread = power_point_thread_class()
        power_point_thread.start()
    else:
        power_point_thread.stop()
    save_settings_tofile()
    with suppress(Exception):
        systray.update_menu()
        
def on_systray_click_about():
    global version
    response = messagebox.askyesno('Success', f'{t("vMix Helper version")} {version}\n{t("Do you want to check for update?")}')
    if response:
        open_web('vmix-helper')
    
def on_systray_click_enable_framing_layers():
    global menu_settings
    global frame_thread_1
    menu_settings['enable_framing_layout_on_click_output_window'] = not menu_settings['enable_framing_layout_on_click_output_window']
    if menu_settings['enable_framing_layout_on_click_output_window']:
        with suppress(Exception):
            frame_window_layout = frame_layout(main_root)
            frame_thread_1 = frame_thread(frame_window_layout)
            frame_thread_1.start()
    elif frame_thread_1 is not None:
        old_thread = frame_thread_1
        frame_thread_1 = None
        with suppress(Exception):
            old_thread.stop()
        with suppress(Exception):
            old_thread.layout_frame_window.exit()

    save_settings_tofile()
    with suppress(Exception):
        systray.update_menu()
        
def get_vdd_devices():
    base_path = r'System\CurrentControlSet\Enum\ROOT\DISPLAY'
    devices = []
    is_enabled = False
    with suppress(Exception):
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base_path, 0, winreg.KEY_READ) as base_key:
            index = 0
            while True:
                try:
                    sub_name = winreg.EnumKey(base_key, index)
                except OSError:
                    break
                index += 1
                try:
                    with winreg.OpenKey(base_key, sub_name, 0, winreg.KEY_READ) as device_key:
                        hardware_id = winreg.QueryValueEx(device_key, 'HardwareID')[0]
                        if 'Root\\MttVDD' in hardware_id:
                            try:
                                config_flags = winreg.QueryValueEx(device_key, 'ConfigFlags')[0]
                            except OSError:
                                config_flags = 0
                            devices.append(f'ROOT\\DISPLAY\\{sub_name}')
                            if is_enabled == False and not bool(config_flags) == True:
                                is_enabled = True
                except OSError:
                    continue
    return devices, is_enabled

def get_vdd_status():
    return get_vdd_devices()[1]

enable_vdd = get_vdd_status()

class VideoDownloaderApp:
    BG_COLOR = '#2d2d2d'
    TEXT_COLOR = '#ffffff'
    ACCENT_COLOR = '#404040'
    
    class Aria2cjsonrpcFD(ExternalFD):
        AVAILABLE_OPT = '-v'
        SUPPORTED_PROTOCOLS = ('http', 'https', 'ftp', 'ftps', 'dash_frag_urls', 'm3u8_frag_urls')
        send_rpc = None

        @contextmanager
        def managed_popen(self, info_dict, *args, **kwargs):
            global aria2c_processes
            kwargs['creationflags'] = kwargs.get('creationflags', 0) | subprocess.CREATE_NO_WINDOW
            proc = subprocess.Popen(*args, **kwargs)
            proc.stderr_result = ''
            proc.stdout_result = ''
            uuid_str = str(uuid.uuid4())
            aria2c_processes[uuid_str] = proc
            aria2c_not_responding = False
            try:
                yield proc
            except TransportError:
                if proc.poll() == None:
                    aria2c_not_responding = True
                    raise
            except Exception as e:
                raise
            finally:
                if aria2c_not_responding:
                    with suppress(Exception):
                        proc.kill()
                    proc.wait()
                    del aria2c_processes[uuid_str]
                else:
                    with suppress(Exception):
                        self.send_rpc('aria2.shutdown')
                    status = {
                        'filename': info_dict.get('_filename'),
                        'status': 'saving',
                        'elapsed': 0,
                        'info_dict':info_dict,
                        'downloaded_bytes': 0,
                    }
                    self._hook_progress(status, info_dict)
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        proc.terminate()
                        time.sleep(0.2)
                        if proc.poll() == None:
                            proc.kill()
                        proc.wait()
                    except:
                        pass
                    stdout, stderr = proc.communicate()
                    proc.stderr_result = stderr.strip() if stderr is not None else ''
                    proc.stdout_result = stdout.strip() if stdout is not None else ''
                    if proc.stdout: proc.stdout.close()
                    if proc.stderr: proc.stderr.close()
                    if proc.stdin: proc.stdin.close()
                    del aria2c_processes[uuid_str]
                
        @staticmethod
        def supports_manifest(manifest):
            UNSUPPORTED_FEATURES = [
                r'#EXT-X-BYTERANGE',
            ]
            check_results = (not re.search(feature, manifest) for feature in UNSUPPORTED_FEATURES)
            return all(check_results)

        @staticmethod
        def _aria2c_filename(fn):
            return fn if os.path.isabs(fn) else f'.{os.path.sep}{fn}'

        def _call_downloader(self, tmpfilename, info_dict):
            if 'no-external-downloader-progress' not in self.params.get('compat_opts', []):
                info_dict['__rpc'] = {
                    'port': find_available_port() or 19190,
                    'secret': str(uuid.uuid4()),
                }
            return super()._call_downloader(tmpfilename, info_dict)
            
        def _make_cmd(self, tmpfilename, info_dict):
            cmd = [self.exe, '-c',
                   '--console-log-level=error', '--summary-interval=0', '--download-result=hide',
                   '--http-accept-gzip=true', '--file-allocation=none', '-x16', '-j16', '-s16',
                   '--connect-timeout=15', '--auto-save-interval=1','--allow-overwrite=true',
                   '--auto-file-renaming=false','--always-resume=false', '--force-save=true']

            if 'fragments' in info_dict:
                cmd += ['--allow-piece-length-change=true']
            else:
                cmd += ['--min-split-size', '1M']

            if info_dict.get('http_headers') is not None:
                for key, val in info_dict['http_headers'].items():
                    cmd += ['--header', f'{key}: {val}']
                
            cmd += cli_option(self.params, '--timeout', 'socket_timeout', '=')
            cmd += cli_option(self.params, '--retry-wait', 'retry_sleep', '=')
            cmd += cli_option(self.params, '--max-tries', 'retries', '=')
            
            cmd += self._option('--max-overall-download-limit', 'ratelimit')
            cmd += self._option('--interface', 'source_address')
            cmd += self._option('--all-proxy', 'proxy')
            cmd += self._bool_option('--check-certificate', 'nocheckcertificate', 'false', 'true', '=')
            cmd += self._bool_option('--remote-time', 'updatetime', 'true', 'false', '=')
            cmd += self._bool_option('--show-console-readout', 'noprogress', 'false', 'true', '=')
            cmd += self._configuration_args()

            if '__rpc' in info_dict:
                cmd += [
                    '--enable-rpc',
                    f'--rpc-listen-port={info_dict['__rpc']['port']}',
                    f'--rpc-secret={info_dict['__rpc']['secret']}']

            dn = os.path.dirname(tmpfilename)
            if dn:
                cmd += ['--dir', self._aria2c_filename(dn) + os.path.sep]
            if 'fragments' not in info_dict:
                cmd += ['--out', self._aria2c_filename(os.path.basename(tmpfilename))]
            if 'fragments' in info_dict:
                cmd += ['--uri-selector=inorder']
                url_list_file = '%s.frag.urls' % tmpfilename
                url_list = []
                for frag_index, fragment in enumerate(info_dict['fragments']):
                    fragment_filename = '%s-Frag%d' % (os.path.basename(tmpfilename), frag_index)
                    url_list.append('%s\n\tout=%s' % (fragment['url'], self._aria2c_filename(fragment_filename)))
                stream, _ = self.sanitize_open(url_list_file, 'wb')
                stream.write('\n'.join(url_list).encode())
                stream.close()
                cmd += ['-i', self._aria2c_filename(url_list_file)]
            else:
                cmd += ['--', info_dict['url']]
            return cmd

        def sanitized_Request(self, url, *args, **kwargs):
            url, auth_header = extract_basic_auth(escape_url(sanitize_url(url)))
            if auth_header is not None:
                headers = args[1] if len(args) >= 2 else kwargs.setdefault('headers', {})
                headers['Authorization'] = auth_header
            return yt_dlp.networking.common.Request(url, *args, **kwargs)

        def aria2c_rpc(self, rpc_port, rpc_secret, method, params=()):
            sanitycheck = str(uuid.uuid4())
            d = json.dumps({
                'jsonrpc': '2.0',
                'id': sanitycheck,
                'method': method,
                'params': [f'token:{rpc_secret}', *params],
            }).encode('utf-8')
            request = self.sanitized_Request(
                f'http://localhost:{rpc_port}/jsonrpc',
                data=d, headers={
                    'Content-Type': 'application/json',
                    'Content-Length': f'{len(d)}',
                    'Ytdl-request-proxy': '__noproxy__',
                }, extensions={'timeout':3})

            with self.ydl.urlopen(request) as r:
                resp = json.load(r)
            assert resp.get('id') == sanitycheck, 'Something went wrong with RPC server'
            return resp['result']


        def _call_process(self, cmd, info_dict):
            for ph in self.params.get('progress_hooks'):
                if ph not in self._progress_hooks:
                    self._progress_hooks.append(ph)
                    
            if '__rpc' not in info_dict:
                return super()._call_process(cmd, info_dict)

            self.send_rpc = functools.partial(self.aria2c_rpc, info_dict['__rpc']['port'], info_dict['__rpc']['secret'])
            started = time.time()

            fragmented = 'fragments' in info_dict
            frag_count = len(info_dict['fragments']) if fragmented else 1
            status = {
                'filename': info_dict.get('_filename'),
                'status': 'downloading',
                'elapsed': 0,
                'info_dict':info_dict,
                'downloaded_bytes': 0,
                'fragment_count': frag_count if fragmented else None,
                'fragment_index': 0 if fragmented else None,
                'eta':0
            }
            self._hook_progress(status, info_dict)

            def get_stat(key, *obj, average=False):
                val = tuple(filter(None, map(float, traverse_obj(obj, (..., ..., key))))) or [0]
                return sum(val) / (len(val) if average else 1)

            def rpc_call(process, method, params=(), attempts=25):
                for attempt in range(attempts):
                    try:
                        return self.send_rpc(method, params)
                    except TransportError:
                        if process.poll() is not None or attempt == attempts - 1:
                            raise
                        time.sleep(0.2)

            restarts = 0
            while True:
                try:
                    with self.managed_popen(info_dict, cmd, text=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) as p:
                        time.sleep(0.2)
                        retval = p.poll()
                        while retval is None:
                            active = rpc_call(p, 'aria2.tellActive')
                            wait = rpc_call(p, 'aria2.tellWaiting', [0, frag_count])
                            completed = rpc_call(p, 'aria2.tellStopped', [0, frag_count])

                            downloaded = get_stat('totalLength', completed) + get_stat('completedLength', active)
                            speed = get_stat('downloadSpeed', active)
                            total = frag_count * get_stat('totalLength', active, completed, wait, average=True)

                            if total < downloaded:
                                total = None

                            status.update({
                                'downloaded_bytes': int(downloaded),
                                'speed': speed,
                                'total_bytes': None if fragmented else total,
                                'total_bytes_estimate': total,
                                'eta': ((total - downloaded) / (speed or 1)) if total is not None else status['eta'],
                                'fragment_index': min(frag_count, len(completed) + 1) if fragmented else None,
                                'elapsed': time.time() - started
                            })

                            self._hook_progress(status, info_dict)
                            if not active and len(completed) >= frag_count:
                                for item in completed:
                                    if 'error' in item.get('status', ''):
                                        raise DownloadError(item.get('errorMessage', 'aria2c error'))
                                break

                            time.sleep(0.2)
                            retval = p.poll()
                    return '', p.stderr_result, p.returncode
                except TransportError:
                    restarts += 1
                    if restarts > 3:
                        raise DownloadError('aria2c RPC is not responding')
                except Exception as e:
                    raise

    @classmethod
    def patch_parse_impersonate_targets(cls):
        if not hasattr(yt_dlp.YoutubeDL, '_orig_parse_impersonate_targets'):
            orig = yt_dlp.YoutubeDL._parse_impersonate_targets
            
            def patched_func(ydl_self, impersonate):
                if impersonate in (True, ''):
                    ydl_self.impersonate = True
                else:
                    ydl_self.impersonate = False
                return orig(ydl_self, impersonate)

            yt_dlp.YoutubeDL._orig_parse_impersonate_targets = orig
            yt_dlp.YoutubeDL._parse_impersonate_targets = patched_func

    def CenterWindowToDisplay(self,Screen: tk.Misc, width: int, height: int):
        screen_width = Screen.winfo_screenwidth()
        screen_height = Screen.winfo_screenheight()
        x = int((screen_width/2) - (width/2))
        y = int((screen_height/2) - (height/2))
        return f'{width}x{height}+{x}+{y}'

    def style_dropdown_listbox(self, event, font):
        combo_widget = event.widget
        popdown = combo_widget.tk.call('ttk::combobox::PopdownWindow', combo_widget)
        listbox = popdown + '.f.l'
        combo_widget.tk.call(listbox, 'configure', 
            '-background', '#2d2d2d', 
            '-foreground', '#ffffff',
            '-selectbackground', '#505050',
            '-selectforeground', '#ffffff',
            '-font', font
        )
    
    def __init__(self, root, url='', cookies=None, userAgent=''):
        self.impersonate = False
        self.debug = False
        self.patch_parse_impersonate_targets()
        _BY_NAME['aria2c'] = self.Aria2cjsonrpcFD
        self.url = url
        prepare_temp_folder()
        self.raw_cookies = cookies if cookies else None
        self.userAgent = userAgent or ''
        self.spinner = None
        self.cookies_file = None
        self.root = tk.Toplevel(root)
        self.root.title(t('Video Downloader yt-dlp GUI'))
        self.root.configure(bg='#2d2d2d')
        self.root.geometry(self.CenterWindowToDisplay(self.root, 1150, 660))
        self.root.resizable(False, False)
        self.root.iconphoto(False, ImageTk.PhotoImage(icon))
        
        style = ttk.Style()

        try:
            style.element_create('Clam.trough', 'from', 'clam')
            style.element_create('Clam.pbar', 'from', 'clam')
            style.element_create('Clam.Combobox.field', 'from', 'clam')
            style.element_create('Clam.Combobox.arrow', 'from', 'clam')
            style.layout('ClamLike.Horizontal.TProgressbar', [
                ('Clam.trough', {
                    'sticky': 'nswe',
                    'children': [
                        ('Clam.pbar', {'side': 'left', 'sticky': 'ns'})
                    ]
                })
            ])

            style.configure(
                'ClamLike.Horizontal.TProgressbar',
                troughcolor='#dcdcdc',
                background='#4a6984',
                bordercolor='#a3a3a3',
                lightcolor='#4a6984',
                darkcolor='#4a6984',
                borderwidth=1,
                thickness=16
            )
            
            style.layout('Dark.TCombobox', [
                ('Clam.Combobox.field', {
                    'sticky': 'nswe',
                    'children': [
                        ('Combobox.padding', {
                            'expand': '1',
                            'sticky': 'nswe',
                            'children': [
                                ('Clam.Combobox.arrow', {'side': 'right', 'sticky': 'ns'}),
                                ('Combobox.textarea', {'sticky': 'nswe'})
                            ]
                        })
                    ]
                })
            ])

            style.configure('Dark.TCombobox',
                fieldbackground='#3c3c3c',
                background='#2d2d2d',
                foreground='#ffffff',
                selectbackground='#505050',
                selectforeground='#ffffff',
                bordercolor='#555555',
                lightcolor='#3c3c3c',
                darkcolor='#3c3c3c',
                arrowcolor='#ffffff'
            )
            style.map('Dark.TCombobox',
                fieldbackground=[('readonly', '#3c3c3c'), ('focus', '#484848')],
                foreground=[('readonly', '#ffffff')]
            )
        except tk.TclError:
            pass

        def create_checklist_combobox():
            self.current_info = None
            self.advance_videos_map = {}
            self.advance_audios_map = {}
            self.basic_videos_audios_map = {}
            self.subtitles_map = {}
            
            url_frame = tk.Frame(self.root, bg=self.BG_COLOR)
            url_frame.pack(pady=10, fill='x')

            url_frame.columnconfigure(1, weight=1)

            self.dropdown_font = Font(family='Segoe UI', size=12, weight='bold')
            self.small_dropdown_font = Font(family='Segoe UI', size=10, weight='normal')
            
            tk.Label(url_frame, text=t('URL:'), font=self.dropdown_font, fg=self.TEXT_COLOR, bg=self.BG_COLOR).grid(row=0, column=0, padx=(20, 5), sticky='e')

            self.download_url = StringVar(value=self.url)
            self.download_url_widget = tk.Entry(url_frame, textvariable=self.download_url, font=('Arial', 11))
            self.download_url_widget.grid(row=0, column=1, padx=5, sticky='ew')
            self.download_url_widget.bind('<Button-3>', right_click_menu)
            self.download_url_widget.bind('<Button-1>', lambda event: self.download_url_widget.after(1, lambda: self.download_url_widget.select_range(0, tk.END)))

            self.fetch_info_btn = tk.Button(url_frame, text=t('Get Info'), command=lambda: main_root.after(0, self.handle_new_url, self.download_url.get(), None), font=('Arial', 11), fg=self.TEXT_COLOR, bg=self.BG_COLOR, width=12)
            self.fetch_info_btn.grid(row=0, column=2, padx=(5, 20), sticky='w')

            self.title_label = tk.Label(self.root, text='', font=('Arial', 16, 'bold'), fg=self.TEXT_COLOR, bg=self.BG_COLOR, anchor='w', wraplength=700, justify='left')
            self.title_label.pack(fill='x', padx=20, pady=(5, 2))
            
            self.duration_label = tk.Label(self.root, text='', font=('Arial', 11), fg='#b0b0b0', bg=self.BG_COLOR, anchor='w')
            self.duration_label.pack(fill='x', padx=20, pady=(0, 5))

            self.thumb_canvas = tk.Canvas(self.root, width=533, height=300, bg=self.ACCENT_COLOR, highlightthickness=0)
            self.thumb_canvas.pack(pady=10)
            self.thumb_text = self.thumb_canvas.create_text(266, 150, text='', fill=self.TEXT_COLOR, font=('Arial', 14))
            self.thumb_image = None

            self.combo_frame = tk.Frame(self.root, bg=self.BG_COLOR)
            self.combo_frame.pack(pady=10, fill='x')
            self.combo_frame.columnconfigure(0, weight=1)
            self.combo_frame.columnconfigure(1, weight=1)
            
            self.format_var_basic = tk.StringVar()
            self.format_var_subtitles = tk.StringVar()
            self.format_var_advance_video = tk.StringVar()
            self.format_var_advance_audio = tk.StringVar()
            
            self.combo_frame.columnconfigure(0, weight=0)
            self.combo_frame.columnconfigure(1, weight=1)
            
            self.dropdown_basic = ttk.Combobox(self.combo_frame, textvariable=self.format_var_basic, font=self.dropdown_font, width=80, state='disabled', style='Dark.TCombobox')
            self.dropdown_basic.bind('<Button-1>', lambda event, font=self.dropdown_font: self.style_dropdown_listbox(event,font))
            self.dropdown_basic.grid(row=0, column=0, columnspan=4, padx=(20,5), pady=5, sticky='ew')

            self.dropdown_subtitles_label = tk.Label(self.combo_frame, text=f'{t('Subtitles')}: ', font=self.dropdown_font, fg='#b0b0b0', bg=self.BG_COLOR, anchor='w')
            self.dropdown_subtitles_label.grid(row=1, column=0, padx=(15, 5), pady=5, sticky='w')
            
            self.dropdown_subtitles = ChecklistCombobox(self.combo_frame, font=self.dropdown_font, state='disabled', style='Dark.TCombobox')
            self.dropdown_subtitles.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
            
            self.dropdown_subtitles_format_label = tk.Label(self.combo_frame, text=f'{t('Subtitle Format')}: ', font=self.dropdown_font, fg='#b0b0b0', bg=self.BG_COLOR, anchor='w')
            self.dropdown_subtitles_format_label.grid(row=1, column=2, padx=(5, 0), pady=5, sticky='w')
            
            self.dropdown_subtitles_format = ttk.Combobox(self.combo_frame, textvariable=self.format_var_subtitles, font=self.dropdown_font, style='Dark.TCombobox', state='disabled')
            self.dropdown_subtitles_format.grid(row=1, column=3, padx=5, pady=5, sticky='ew')
            self.dropdown_subtitles_format.bind('<Button-1>', lambda event, font=self.dropdown_font: self.style_dropdown_listbox(event,font))
            
            
            self.dropdown_advance_video_label = tk.Label(self.combo_frame, text=f'{t('Video')}: ', font=self.dropdown_font, fg='#b0b0b0', bg=self.BG_COLOR, anchor='w')
            self.dropdown_advance_video = ttk.Combobox(self.combo_frame, textvariable=self.format_var_advance_video, font=self.dropdown_font, state='disabled', style='Dark.TCombobox')
            self.dropdown_advance_video.bind('<Button-1>', lambda event, font=self.small_dropdown_font: self.style_dropdown_listbox(event,font))
            
            self.dropdown_advance_audio_label = tk.Label(self.combo_frame, text=f'{t('Audio')}: ', font=self.dropdown_font, fg='#b0b0b0', bg=self.BG_COLOR, anchor='w')
            self.dropdown_advance_audio = ChecklistCombobox(self.combo_frame, textvariable=self.format_var_advance_audio, font=self.dropdown_font, state='disabled', style='Dark.TCombobox')

            self.is_advance = False
            self.advance_switch_btn = tk.Button(self.combo_frame, text=t('Advance'), command=self.advance_switch, font=('Arial', 11), fg=self.TEXT_COLOR, bg=self.BG_COLOR, width=10)
            self.advance_switch_btn.grid(row=0, column=4, padx=(10, 20), pady=5, sticky='ns')

            self.embed_subtitle = BooleanVar(value=True)
            self.embed_subtitle_checkbutton = tk.Checkbutton(self.combo_frame, text=t('Embed Subtitles.'), variable=self.embed_subtitle, font=('Arial', 11), fg='#ffffff', bg='#2d2d2d', activebackground='#2d2d2d', activeforeground='#ffffff', selectcolor='#2d2d2d', state='disabled')
            self.embed_subtitle_checkbutton.grid(row=1, column=4, padx=(10, 20), pady=5, sticky='ns')

            self.btn_frame = tk.Frame(self.root, bg=self.BG_COLOR)
            self.btn_frame.pack(pady=10, fill='x')
            self.btn_frame.columnconfigure(0, weight=1)
            self.btn_frame.columnconfigure(1, weight=1)

            self.download_btn = tk.Button(self.btn_frame, text=t('Download'), command=self.on_download_click, font=('Arial', 11), fg=self.TEXT_COLOR, bg=self.BG_COLOR, width=12, state='disabled')
            self.download_btn.grid(row=0, column=0, padx=20, sticky='e')

            self.close_btn = tk.Button(self.btn_frame, text=t('Close'), command=self.close_window, font=('Arial', 11), fg=self.TEXT_COLOR, bg=self.BG_COLOR, width=12)
            self.close_btn.grid(row=0, column=1, padx=20, sticky='w')

            self.root.attributes('-topmost', True)
            self.root.update()
            self.root.attributes('-topmost', False)
            self.root.focus_force()
            self.root.protocol('WM_DELETE_WINDOW', self.close_window)
            self.filtered_formats = {}
            
            if self.url != '':
                self.handle_new_url(self.url, self.raw_cookies)
        
        main_root.after(0, create_checklist_combobox)
        threading.Thread(target=self.check_yt_dlp_update, daemon=True).start()
        
    def update_yt_dlp(self):
        url = self.url
        cookies_file = self.cookies_file or ''
        user_agent = self.userAgent or ''

        def update():
            time.sleep(0.1)
            process = subprocess.Popen([*pip_command(), 'install', '--upgrade', '--pre', 'yt-dlp[default,curl-cffi]'], creationflags=subprocess.CREATE_NEW_CONSOLE)
            process.wait()
            restart_application(['start_yt_dlp', url, cookies_file, user_agent])
        with suppress(Exception):
            ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(self.thread_fetch.ident),
                                                ctypes.py_object(SystemExit))
        threading.Thread(target=update, daemon=True).start()

    def check_yt_dlp_update(self):
        try:
            process = subprocess.Popen([*pip_command(), 'install', 'yt-dlp', '--upgrade', '--dry-run', '--pre'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
            stdout, stderr = process.communicate()
        except Exception:
            return
        if process.returncode == 0 and 'Collecting yt-dlp' in stdout:
            run_on_ui(self.show_update_button)

    def show_update_button(self):
        if not self.root.winfo_exists():
            return
        if not hasattr(self, 'btn_frame'):
            self.root.after(500, self.show_update_button)
            return
        self.update_btn = tk.Button(self.btn_frame, text=t('yt-dlp Update available (Update now)'), command=self.update_yt_dlp, font=('Arial', 11), fg=self.TEXT_COLOR, bg=self.BG_COLOR)
        self.update_btn.place(relx=1.0, rely=0.5, anchor="e", x=-20)

    def remove_spinner(self):
        if self.spinner is not None:
            with suppress(Exception):
                self.spinner.stop()
                self.spinner.destroy()
            self.spinner = None
            
    def advance_switch(self):
        if self.is_advance:
            self.dropdown_advance_video.grid_remove()
            self.dropdown_advance_audio.grid_remove()
            self.dropdown_advance_video_label.grid_forget()
            self.dropdown_advance_audio_label.grid_forget()
            self.dropdown_basic.grid(row=0, column=0, columnspan=4, padx=(20,5), pady=5, sticky='ew')
            self.advance_switch_btn.config(text=t('Advance'))
            self.dropdown_subtitles_label.grid(row=1, column=0, padx=(15, 5), pady=5, sticky='w')
            self.dropdown_subtitles.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
            self.dropdown_subtitles_format_label.grid(row=1, column=2, padx=(5, 0), pady=5, sticky='w')
            self.dropdown_subtitles_format.grid(row=1, column=3, padx=5, pady=5, sticky='ew')
            self.embed_subtitle_checkbutton.grid(row=1, column=4, padx=(10, 20), pady=5, sticky='ns')
            self.is_advance = False
        else:
            self.dropdown_basic.grid_remove()
            self.dropdown_advance_video_label.grid(row=0, column=0, padx=(15, 5), pady=5, sticky='w')
            self.dropdown_advance_video.grid(row=0, column=1, columnspan=3, padx=5, pady=5, sticky='ew')
            self.dropdown_advance_audio_label.grid(row=1, column=0, padx=(15, 5), pady=5, sticky='w')
            self.dropdown_advance_audio.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky='ew')
            self.advance_switch_btn.config(text=t('Basic'))
            self.dropdown_subtitles_label.grid(row=2, column=0, padx=(15, 5), pady=5, sticky='w')
            self.dropdown_subtitles.grid(row=2, column=1, padx=5, pady=5, sticky='ew')
            self.dropdown_subtitles_format_label.grid(row=2, column=2, padx=(5, 0), pady=5, sticky='w')
            self.dropdown_subtitles_format.grid(row=2, column=3, padx=5, pady=5, sticky='ew')
            self.embed_subtitle_checkbutton.grid(row=2, column=4, padx=(10, 20), pady=5, sticky='ns')
            self.is_advance = True
            
    def handle_new_url(self, url, cookies):
        self.url = url
        self.title_label.config(text='🕒')
        self.duration_label.config(text='🕒')
        self.thumb_canvas.itemconfig(self.thumb_text, text='Loading ...')
        self.thumb_canvas.delete('thumbnail')
        self.thumb_image = None
        self.download_btn.config(state='disabled')
        self.fetch_info_btn.config(state='disabled')
        self.download_url_widget.config(state='disabled')
        self.format_var_basic.set('')
        self.format_var_advance_video.set('')
        self.format_var_advance_audio.set('')
        self.embed_subtitle_checkbutton.config(state='disabled')
        self.dropdown_subtitles_format.config(state='disabled')
        self.dropdown_basic.config(state='disabled')
        self.dropdown_basic['values'] = []
        self.dropdown_advance_video.config(state='disabled')
        self.dropdown_subtitles_format['values'] = []
        self.dropdown_advance_video['values'] = []
        self.dropdown_advance_audio.config(state='disabled')
        self.dropdown_advance_audio.update_values([])
        self.dropdown_subtitles.config(state='disabled')
        self.dropdown_subtitles.update_values([])
        self.remove_spinner()
        self.spinner = ttk.Progressbar(self.root, orient='horizontal', length=200, mode='indeterminate', style='ClamLike.Horizontal.TProgressbar')
        self.spinner.pack(pady=10)
        self.spinner.start(10)
    
        self.thread_fetch = threading.Thread(target=self.fetch_metadata, args=(url,cookies), daemon=True)
        self.thread_fetch.start()
        
    def fetch_metadata(self, url, cookies, tries=1):

        self.cookies_file = None
        ydl_opts = {
            'noplaylist': True,
            'flat_playlist': True,
            'extract_flat': 'in_playlist',
            'playlist_items': '1',
            'no_color': not self.debug,            
            'skip_download': True,
            'quiet': not self.debug, 
            'verbose': self.debug,
            'subtitleslangs': ['all'],
            'writesubtitles':True,
            'socket_timeout': 15,
            'noprogress': not self.debug,
            'no_warnings': not self.debug,
            'js_runtimes': {
                'deno': {
                    'path': 'deno.exe'
                }
            }
        }
        if 'tiktok.com' in self.url:
            ydl_opts['http_headers'] = {'Referer':'https://tiktok.com'}
        if not self.debug:
            ydl_opts['logger'] = None
            
        if cookies:
            self.cookies_file = os.path.join(os.path.join(os.environ.get('TEMP', ''), 'vmix_helper_video_downloader_tmp'), f'{str(uuid.uuid4())}.txt')
            with open(self.cookies_file, 'w') as file:
                file.write(cookies)
            ydl_opts['cookiefile'] =  self.cookies_file
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
            self.impersonate = getattr(ydl, 'impersonate', False)
            if 'entries' in info:
                if info['entries']:
                    first_entry = info['entries'][0]
                    video_url = first_entry.get('url') or f'https://www.youtube.com/watch?v={first_entry['id']}'
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl_single:
                        info = ydl_single.extract_info(video_url, download=False)
                else:
                    raise Exception('No videos found at this URL.')
            
            self.current_info = info
            run_on_ui(self.update_ui_with_metadata, info)
        except SystemExit:
            return
        except Exception as e:
            if any(site in self.url for site in sites_need_more_than_try) and tries<5:
                self.fetch_metadata(url, cookies, tries+1)
                return
            CustomMessageBox(self.root, msg_type='error', title=t('Error'),message=f'{t('Failed to fetch video details:')}\n{e}')
            def clear_widgets():
                if not self.root.winfo_exists():
                    return
                self.title_label.config(text='')
                self.duration_label.config(text='')
                self.thumb_canvas.itemconfig(self.thumb_text, text='')
                self.fetch_info_btn.config(state='normal')
                self.download_url_widget.config(state='normal')
                self.remove_spinner()
            run_on_ui(clear_widgets)

    def update_ui_with_metadata(self, info):
        if not self.root.winfo_exists():
            return
        self.remove_spinner()
        self.title_label.config(text=info.get('title', t('Unknown Title')))
        self.duration = info.get('duration')
        if self.duration:
            self.duration_label.config(text=f'🕒 {str(timedelta(seconds=self.duration))}')
        else:
            self.duration = 0
            self.duration_label.config(text=f'🕒 {t('Live / Unknown')}')

        thumbnail_url = info.get('thumbnail')
        if thumbnail_url:
            threading.Thread(target=self.load_thumbnail, args=(thumbnail_url,), daemon=True).start()

        formats = info.get('formats', [])
        self.filtered_formats = {}
        
        advance_videos = []
        advance_videos.append(t('None'))
        advance_audios = []
        basic_videos_audios = []
        subtitles = []
        self.advance_videos_map.clear()
        self.advance_videos_map[t('None')] = {
                    'format_id':'',
                    'ext':''
                }
        self.advance_audios_map.clear()
        self.basic_videos_audios_map.clear()
        self.subtitles_map.clear()
        basic_videos_audios_filtered = {}
        self.basic_audio_info = {
            'format_id':'',
            'language':'',
            'is_orginal':False,
            'size':0,
            'ext':'',
            'tbr':0
        }

        for f in formats:
            width = f.get('width')
            height = f.get('height')

            if '+' in f.get('format_id'):continue

            format_id = f.get('format_id')
            fps = '' if f.get('fps') == None else f' - {f.get('fps')} {t('FPS')}'
            bitrate = '' if f.get('tbr') == None else f' - {f.get('tbr')} Kbps'
            contain_audio = f.get('acodec') != 'none'
            is_orginal_audio = f.get('format_note') !=None and 'original' in f.get('format_note').lower()
            filesize = f.get('filesize') or f.get('filesize_approx') or 0
            
            ext = f.get('ext').upper()
            resolution = (f' - {f.get('resolution')}' if f.get('resolution')is not None else '').title()
            vcodec = f'{(f.get('container') + '-' if f.get('container') !=None else '')}{f.get('vcodec').split('.')[0] if f.get('vcodec')!=None else 'UNKNOWN'}'.upper()
            acodec = f'{(f.get('container') + '-' if f.get('container') !=None else '')}{f.get('acodec').split('.')[0] if f.get('acodec')!=None else 'UNKNOWN'}'.upper()
            if filesize > 0:
                size_include_audio_str = ' - ' + self.parse_size(filesize+(self.basic_audio_info.get('size',0) if f.get('acodec') == 'none' else 0))
                size_str = ' - ' + self.parse_size(filesize)
            else:
                if type(f.get('tbr')).__name__ == 'float' or type(f.get('tbr')).__name__ == 'int':
                    if self.duration>0:
                        size_include_audio_str = ' - ~' + self.parse_size(int(((f.get('tbr') / 8)*self.duration)*1000)+(self.basic_audio_info.get('size',0) if f.get('acodec') == 'none' else 0))
                        size_str = ' - ~' + self.parse_size(int(((f.get('tbr') / 8)*self.duration)*1000))
                    else:
                        size_str = size_include_audio_str = ''
                else:
                    size_str = size_include_audio_str = f' - {t('Size')} ({t('UNKNOWN')})'
           
            if f.get('language') != None:
                language = f' - {t('Language')} ({self.code_to_language(f.get('language'))})' + (' Original' if is_orginal_audio else '')
            else:
                language = self.basic_audio_info['language']
            
            if f.get('vcodec')=='none' and f.get('acodec') != 'none':
                advance_label = f'{ext}{language}{bitrate}{size_str} - Codec ({acodec})'
                if advance_label not in advance_audios:
                    advance_audios.append(advance_label)
                    self.advance_audios_map[advance_label] = {
                        'format_id':format_id,
                        'ext':ext.lower()
                    }
                if ('webm' in f.get('ext')) or ('webm' not in f.get('ext') and 'webm' not in self.basic_audio_info['ext']):
                    if (is_orginal_audio) or (is_orginal_audio == False and self.basic_audio_info['is_orginal'] == False):
                        self.basic_audio_info['format_id'] = format_id
                        if f.get('language') !=None:
                            self.basic_audio_info['language'] = f' - {t('Language')} ({self.code_to_language(f.get('language'))})'
                        else:
                            self.basic_audio_info['language'] = ''
                        self.basic_audio_info['size'] = filesize
                        if self.basic_audio_info['size'] == 0 and (type(f.get('tbr')).__name__ == 'float' or type(f.get('tbr')).__name__ == 'int'):
                            self.basic_audio_info['size'] = int(((f.get('tbr') / 8)*self.duration)*1000)
                        self.basic_audio_info['is_orginal'] = is_orginal_audio
                        self.basic_audio_info['tbr'] = f.get('tbr') or 0
                        self.basic_audio_info['ext'] = f.get('ext')
                        basic_label = f'{ext}{resolution}{fps}{self.basic_audio_info['language']}{size_str}'
                        basic_videos_audios_filtered['Audio Only'] = {
                            'format_id':format_id,
                            'basic_label':basic_label,
                            'is_orginal_audio':is_orginal_audio,
                            'ext':ext.lower(),
                            'contain_audio':True,
                            'advance_label':advance_label
                        }

            if f.get('vcodec')!='none':
                audio_status = f' - Embedded Audio{language.replace(t('Language'),' ').replace(' - ','')}' if f.get('acodec')!='none' else ' - No Audio'
                advance_label = f'{ext}{resolution}{audio_status}{bitrate}{fps}{size_str} - Codecs (video={vcodec}' + (' audio=' + acodec if f.get('acodec')!='none' else '') + ')'
                basic_label = f'{ext}{resolution}{language}{fps}{size_include_audio_str}'
                if advance_label not in advance_videos:
                    advance_videos.append(advance_label)
                    self.advance_videos_map[advance_label] = {
                        'format_id':format_id,
                        'ext':ext.lower()
                    }
                if f.get('tbr') != None or f.get('filesize') != None or f.get('filesize_approx') != None or (height is not None and height not in basic_videos_audios_filtered):
                    basic_videos_audios_filtered[height] = {
                        'format_id':format_id,
                        'basic_label':basic_label,
                        'is_orginal_audio':is_orginal_audio,
                        'ext':ext.lower(),
                        'contain_audio':contain_audio
                    }
        for ff in basic_videos_audios_filtered:
            basic_videos_audios.append(basic_videos_audios_filtered[ff]['basic_label'])
            self.basic_videos_audios_map[basic_videos_audios_filtered[ff]['basic_label']] = {
                'format_id':basic_videos_audios_filtered[ff]['format_id'],
                'ext':basic_videos_audios_filtered[ff]['ext'],
                'contain_audio':basic_videos_audios_filtered[ff]['contain_audio']
            }
        
        self.dropdown_basic['values'] = basic_videos_audios
        self.dropdown_basic.config(state='readonly')
        self.dropdown_advance_video['values'] = advance_videos
        self.dropdown_advance_video.config(state='readonly')
        self.dropdown_advance_audio.update_values(advance_audios) 
        self.dropdown_advance_audio.config(state='readonly')
        self.dropdown_advance_audio.set([basic_videos_audios_filtered.get('Audio Only',{}).get('advance_label','')])
        
        self.embed_subtitle_checkbutton.config(state='normal')
        self.dropdown_subtitles_format.config(state='readonly')
        
        if len(basic_videos_audios)>0:
            self.dropdown_basic.current(len(basic_videos_audios)-1)
        self.dropdown_advance_video.current(len(advance_videos)-1)
            
        self.download_btn.config(state='normal')
        self.fetch_info_btn.config(state='normal')
        self.download_url_widget.config(state='normal')
        
        subtitles_obj = info.get('subtitles', {})
        for subtitle in subtitles_obj:
            language_full_name = self.code_to_language(subtitle)
            subtitles.append(language_full_name)
            self.subtitles_map[language_full_name] = subtitle
            
        youtube_auto_generated_langs_list = ['aa', 'af', 'ak', 'am', 'ar', 'as', 'az', 'ba', 'be', 'bg', 'bho', 'bn', 'bo', 'br', 'br-fr', 'bs', 'ca',
            'ca-es', 'ca-fr', 'ceb', 'co', 'co-fr', 'cs', 'cy', 'da', 'de', 'dv', 'dz', 'ee', 'el', 'en', 'en-GB', 'eo', 'es', 'es-es', 'et', 'eu', 'eu-es',
            'fa', 'fi', 'fil', 'fo', 'fr', 'fr-fr', 'fy', 'ga', 'gd', 'gl', 'gl-es', 'gn', 'gu', 'gv', 'ha', 'haw', 'hi', 'hr', 'hu', 'hy', 'id', 'ig', 'is',
            'it', 'iu', 'ja', 'jv', 'ka', 'kk', 'kl', 'km', 'kn', 'ko', 'ku', 'ky', 'la', 'lb', 'lg', 'ln', 'lo', 'lt', 'luo', 'lv', 'mfe', 'mg', 'mi', 'mk',
            'ml', 'mn', 'mr', 'ms', 'mt', 'my', 'ne', 'nl', 'no', 'nso', 'oc', 'oc-es', 'oc-fr', 'om', 'or', 'os', 'pa', 'pl', 'ps', 'pt', 'pt-BR', 'pt-PT',
            'qu', 'rn', 'ro', 'ru', 'rw', 'sa', 'sd', 'sg', 'si', 'sk', 'sl', 'sn', 'so', 'sq', 'sr', 'ss', 'st', 'su', 'sv', 'sw', 'ta', 'te', 'tg', 'th',
            'ti', 'tk', 'tn', 'to', 'tr', 'ts', 'tt', 'ug', 'uk', 'ur', 'uz', 've', 'vi', 'wo', 'xh', 'yi', 'yo', 'zh-Hans', 'zh-Hant', 'zu']
       
        auto_subtitles_obj = info.get('automatic_captions', {})
        for auto_subtitle in auto_subtitles_obj:
            if auto_subtitle in youtube_auto_generated_langs_list:
                language_full_name = f'{self.code_to_language(auto_subtitle)} ({t('Auto Generated')})'
                subtitles.append(language_full_name)
                self.subtitles_map[language_full_name] = auto_subtitle
                
        self.dropdown_subtitles.update_values(subtitles) 
        self.dropdown_subtitles.config(state='readonly')

        subtitles_available_formats = sorted(list({item['ext'] for lang_subtitles in info.get('subtitles', {}).values() for item in lang_subtitles} | {item['ext'] for lang_subtitles in info.get('automatic_captions', {}).values() for item in lang_subtitles}))
        self.dropdown_subtitles_format['values'] = subtitles_available_formats
        self.format_var_subtitles.set('vtt' if 'vtt' in subtitles_available_formats and any(site in self.url for site in sites_using_vtt_subtitles) else ('srt' if 'srt' in subtitles_available_formats else ''))
        if self.format_var_subtitles.get()=='' and len(subtitles_available_formats)>0:
            self.dropdown_subtitles_format.current(0)
        self.root.deiconify()
        self.root.lift()

    def parse_size(self, size):
        if type(size).__name__ != 'int' and type(size).__name__ != 'float':
            return 'Size (UNKNOWN)'
        if size >= 1073741824:
            return str(round(size / 1073741824, 2)) + ' GB'
        if size >= 1048576:
            return str(round(size / 1048576, 2)) + ' MB'
        if size >= 1024:
            return str(round(size / 1024, 2)) + ' KB'
        return str(round(max(size, 0))) + ' B'
            
    def to_windows_filename(self, _text, replacement = ''):
        safe_text = re.sub(r'[\\/:*?"<>|]', replacement, _text)
        safe_text = re.sub(r'[\x00-\x1f\x7f]', '', safe_text)
        safe_text = safe_text.strip(' .')
        base_name = safe_text.split('.')[0].upper()
        reserved_names = {
            'CON', 'PRN', 'AUX', 'NUL',
            'COM1', 'COM2', 'COM3', 'COM4', 'COM5', 'COM6', 'COM7', 'COM8', 'COM9',
            'LPT1', 'LPT2', 'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9'
        }
        if base_name in reserved_names:
            safe_text = f'{replacement}{safe_text}'
        return safe_text if safe_text else 'unnamed_file'
        
    def parse_time(self, _time):
        try:
            time = int(_time)
        except:
            return str(timedelta(seconds=0))
        return str(timedelta(seconds=time))
        
    def load_thumbnail(self, url):
        try:
            session = requests.Session()

            if self.cookies_file is not None:
                cookies = http.cookiejar.MozillaCookieJar(self.cookies_file)
                cookies.load(ignore_discard=True, ignore_expires=True)
                session.cookies = cookies
            session.headers.update({
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36' if self.userAgent == '' else self.userAgent
            })
            response = session.get(url, timeout=15)
            image = Image.open(io.BytesIO(response.content))
            image.thumbnail((533, 300), Image.Resampling.LANCZOS)
            image.load()
        except:
            run_on_ui(self.show_thumbnail_error)
            return
        run_on_ui(self.show_thumbnail, image)

    def show_thumbnail(self, image):
        if not self.root.winfo_exists():
            return
        self.thumb_image = ImageTk.PhotoImage(image, master=self.root)
        self.thumb_canvas.delete('thumbnail')
        self.thumb_canvas.create_image(266, 150, anchor='center', image=self.thumb_image, tags='thumbnail')

    def show_thumbnail_error(self):
        if not self.root.winfo_exists():
            return
        self.thumb_canvas.itemconfig(self.thumb_text, text=t('Failed to load image'))

    def on_download_click(self):
        select_format_ids = []
        ext = 'mp4'
        if self.is_advance:
            if self.format_var_advance_video.get() != t('None'):
                video_info = self.advance_videos_map.get(self.format_var_advance_video.get())
                if video_info and video_info.get('format_id'):
                    select_format_ids.append(video_info.get('format_id'))
            for option in self.dropdown_advance_audio.get():
                audio_info = self.advance_audios_map.get(option)
                if audio_info and audio_info.get('format_id'):
                    select_format_ids.append(audio_info.get('format_id'))
            if (len(select_format_ids)==0):
                if len(self.dropdown_subtitles.get())>0:
                    ext = self.format_var_subtitles.get()
                else:
                    return
            if self.advance_videos_map.get(self.format_var_advance_video.get(),{}).get('ext','') != '':
                ext = self.advance_videos_map.get(self.format_var_advance_video.get()).get('ext')
            elif len(self.dropdown_advance_audio.get()) == 1:
                if self.advance_audios_map.get(self.dropdown_advance_audio.get()[0],{}).get('ext','') != '':
                    ext = self.advance_audios_map.get(self.dropdown_advance_audio.get()[0]).get('ext')
        else:
            basic_info = self.basic_videos_audios_map.get(self.format_var_basic.get())
            if not basic_info:
                return
            select_format_ids.append(basic_info.get('format_id'))
            if basic_info.get('contain_audio') == False and self.basic_audio_info.get('format_id'):
                select_format_ids.append(self.basic_audio_info['format_id'])
            if basic_info.get('ext') != '':
                ext = basic_info.get('ext')
            if 'webm' in ext:
                ext = 'mp4'
        file_path = filedialog.asksaveasfilename(
            defaultextension=f'.{ext}',
            filetypes=[(f'{ext.upper()} files', f'*.{ext}'), ('All files', '*.*')],
            title='Save Video As',
            initialfile=self.to_windows_filename(self.current_info.get('title', 'video')),
            parent=self.root
        )
        
        if not file_path:
            return
        
        self.show_progress_window(select_format_ids, file_path, ext)
        
    def cancel_download(self, window=None):
        with suppress(Exception):
            self.root.wm_attributes('-disabled', False)
        if window is not None:
            with suppress(Exception):
                main_root.after(0, window.destroy)
        with suppress(Exception):
            ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(self.thread_download.ident),
                                            ctypes.py_object(SystemExit))

    def code_to_language(self, code):
        
        if not code:
            return t('UNKNOWN')
            
        formatted_code = code.strip().replace('_', '-')
        
        buf = ctypes.create_unicode_buffer(128)
        res = GetLocaleInfoEx(formatted_code, 0x00000072, buf, 128)
        return buf.value if res > 0 else code
        
    def show_progress_window(self, format_ids, file_path, ext):
        
        progress_win = tk.Toplevel(self.root)
        progress_win.title('Downloading...')
        progress_win.geometry(self.CenterWindowToDisplay(progress_win, 650, 150))
        progress_win.configure(bg=self.BG_COLOR)
        progress_win.resizable(False, False)
        progress_win.transient(self.root)
        progress_win.iconphoto(False, ImageTk.PhotoImage(icon))
        self.root.wm_attributes('-disabled', True)
        progress_win.protocol('WM_DELETE_WINDOW',lambda: self.cancel_download(window=progress_win))
        
        lbl = tk.Label(progress_win, text=t('Preparing download...'), fg=self.TEXT_COLOR, bg=self.BG_COLOR, font=('Arial', 11))
        lbl.pack(pady=20)

        progress_bar = ttk.Progressbar(progress_win, orient='horizontal', length=500, mode='determinate', style='ClamLike.Horizontal.TProgressbar')
        progress_bar.pack(pady=10)

        selected_subtitle_names = list(self.dropdown_subtitles.get())
        subtitle_format = self.format_var_subtitles.get()
        embed_subtitle = self.embed_subtitle.get()

        def set_progress(text=None, percent=None):
            if not progress_win.winfo_exists():
                return
            if text is not None:
                lbl.config(text=text)
            if percent is not None:
                progress_bar.configure(value=percent)

        def finish_download():
            with suppress(Exception):
                progress_win.destroy()
            with suppress(Exception):
                self.root.wm_attributes('-disabled', False)
        
        def ydl_hook(d):
            if d['status'] == 'saving':
                run_on_ui(set_progress, t('Saving progress.'))
            if d['status'] == 'downloading':
                total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
                downloaded = d.get('downloaded_bytes') or 0
                percent = None
                if downloaded > 0:
                    if total > 0:
                        percent = round((downloaded / total) * 100,1)
                    estimate = '' if d.get('total_bytes') else '~'
                    text = f'{t('Downloading...')} {self.parse_size(downloaded)}{f' {percent}%' if percent is not None else ''} of {estimate}{self.parse_size(total) if total >0 else t('UNKNOWN')} {t('at')} {self.parse_size(d.get('speed') or 0)}/s {t('ETA')} {self.parse_time(d.get('eta',0))} {t('elapsed')} {self.parse_time(d.get('elapsed',0))}{f'\n{t('Fragment')} {d.get('fragment_index',1)} {t('of')} {d.get('fragment_count')} {t('Completed')}' if d.get('fragment_count') is not None else ''}'
                    run_on_ui(set_progress, text, percent)
            elif d['status'] == 'finished':
                run_on_ui(set_progress, t('Processing / Merging Final File...'))

        def run_download(tries=1):
            try:
                info_to_download = copy.deepcopy(self.current_info)
                selected_formats = [f for f in info_to_download.get('formats', []) if f.get('format_id') in format_ids]
                if not selected_formats:
                    info_to_download.pop('requested_formats', None)
                    info_to_download['format_id'] = ''
                    info_to_download['ext'] = ext
                    requsted_format_id = ''
                else:
                    selected_formats.insert(0, selected_formats.pop())
                    info_to_download['requested_formats'] = selected_formats
                    info_to_download['format_id'] = '+'.join(format_ids)
                    info_to_download['ext'] = ext
                    requsted_format_id = info_to_download['format_id']
                self.progress_hooks_function = ydl_hook
                subtitles_langs = [self.subtitles_map[name] for name in selected_subtitle_names if name in self.subtitles_map]
                ydl_opts = {
                    'format': requsted_format_id,
                    'paths': {
                        'home': os.path.dirname(file_path),
                        'temp': os.path.join(os.environ.get('TEMP', ''), 'vmix_helper_video_downloader_tmp'),
                    },
                    'outtmpl': os.path.basename(file_path),
                    'overwrites': True,
                    'external_downloader': 'aria2c',
                    'progress_hooks': [ydl_hook],
                    'quiet': not self.debug,
                    'verbose': self.debug,
                    'no_color': not self.debug,
                    'socket_timeout': 15,
                    'audio_multistreams': True,
                    'retry_sleep': 1,
                    'retries': 3,
                    'skip_download': requsted_format_id == '',
                    'writesubtitles': len(selected_subtitle_names) > 0 and sum(1 for s in selected_subtitle_names if t('Auto Generated') not in s) > 0,
                    'writeautomaticsub': len(selected_subtitle_names) > 0 and sum(1 for s in selected_subtitle_names if t('Auto Generated') in s) > 0,
                    'subtitleslangs': subtitles_langs,
                    'subtitlesformat': subtitle_format,
                    'noprogress': not self.debug,
                    'no_warnings': not self.debug,
                    'writethumbnail': False if (requsted_format_id=='' or 'web' in ext) else True,
                    'embedsubtitles': False if requsted_format_id=='' else embed_subtitle,
                    'merge_output_format': ext,
                    'js_runtimes': {
                        'deno': {
                            'path': 'deno.exe'
                        }
                    },
                    'writemetadata': False if requsted_format_id=='' else True,
                    'postprocessors': [] if requsted_format_id=='' else [{
                        'key': 'FFmpegMetadata',
                        'add_metadata': True
                    }]
                }
                if requsted_format_id!='' and embed_subtitle and len(subtitles_langs)>0:
                    ydl_opts['postprocessors'].append({'key': 'FFmpegEmbedSubtitle','already_have_subtitle': False})
                if requsted_format_id!='' and 'web' not in ext:
                    ydl_opts['postprocessors'].append({'key': 'FFmpegThumbnailsConvertor','format': 'jpg'})
                    ydl_opts['postprocessors'].append({'key': 'EmbedThumbnail'})
                selected_subtitles = {
                                        lang: next((item for item in items if item['ext'] == subtitle_format), None)
                                        for lang, items in info_to_download.get('automatic_captions', {}).items()
                                        if lang in subtitles_langs
                                    } | {
                                        lang: next((item for item in items if item['ext'] == subtitle_format), None)
                                        for lang, items in info_to_download.get('subtitles', {}).items()
                                        if lang in subtitles_langs
                                    }
                info_to_download['requested_subtitles'] = {lang: item for lang, item in selected_subtitles.items() if item is not None}
                if 'tiktok.com' in self.url:
                    ydl_opts['http_headers'] = {'Referer':'https://tiktok.com'}
                if not self.debug:
                    ydl_opts['logger']=None
                if self.cookies_file is not None:
                    ydl_opts['cookiefile'] =  self.cookies_file
                if self.impersonate or 'tiktok.com' in self.url:
                    del ydl_opts['external_downloader']
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    if any(site in self.url for site in sites_no_need_to_refetch):
                        ydl.process_info(info_to_download)
                    else:
                        ydl.download([self.url])
                    
                CustomMessageBox(progress_win, title=t('Success'),message=t('Download completed successfully!'))
            except SystemExit:
                return
            except DownloadCancelled as e:
                return
            except Exception as e:
                if self.debug:
                    msg = traceback.format_exc()
                else:
                    msg = str(e)
                if 'Postprocessing' in msg:
                    msg = f'{msg}\r\n{t('ffmpeg error -> Incompatible files formats.')}'
                    CustomMessageBox(progress_win, msg_type='error', title=t('Error'),message=f'{t('An error occurred:')}\n{msg}')
                else:
                    if any(site in self.url for site in sites_need_more_than_try) and tries<5:
                        run_download(tries+1)
                    else:
                        CustomMessageBox(progress_win, msg_type='error', title=t('Error'),message=f'{t('An error occurred:')}\n{msg}')
            finally:
                if tries == 1:
                    run_on_ui(finish_download)
        self.thread_download = threading.Thread(target=run_download, daemon=True)
        self.thread_download.start()

    def close_window(self):
        cookies_file = self.cookies_file
        if cookies_file is not None and os.path.exists(cookies_file):
            def remove_cookies_file():
                with suppress(Exception):
                    os.remove(cookies_file)
            main_root.after(2000, remove_cookies_file)
        with suppress(Exception):
            ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(self.thread_fetch.ident),
                                                ctypes.py_object(SystemExit))
        with suppress(Exception):
            self.root.destroy()

allowed_websocket_origin_prefixes = ('chrome-extension://', 'extension://', 'moz-extension://', 'safari-web-extension://')

def get_websocket_origin(websocket):
    headers = None
    request = getattr(websocket, 'request', None)
    if request is not None:
        headers = getattr(request, 'headers', None)
    if headers is None:
        headers = getattr(websocket, 'request_headers', None)
    if headers is None:
        return None
    return headers.get('Origin')

async def websocket_handler(websocket):
    origin = get_websocket_origin(websocket)
    if origin and not origin.lower().startswith(allowed_websocket_origin_prefixes):
        await websocket.close(code=1008, reason='Origin not allowed')
        return
    try:
        async for message in websocket:
            url = None
            cookies = None
            userAgent = ''
            try:
                data = json.loads(message)
            except (json.JSONDecodeError, TypeError, ValueError):
                data = message
            if isinstance(data, dict):
                url = data.get('url')
                cookies = data.get('cookies')
                userAgent = data.get('userAgent') or ''
            elif isinstance(data, str):
                url = data
            if isinstance(url, str) and url.strip():
                run_on_ui(VideoDownloaderApp, main_root, url.strip(), cookies if isinstance(cookies, str) else None, userAgent if isinstance(userAgent, str) else '')
    except websockets.exceptions.ConnectionClosed:
        pass

async def start_server_lifecycle():
    async with websockets.serve(lambda ws: websocket_handler(ws), 'localhost', 8765):
        await asyncio.Future()

def start_async_thread():
    if sys.platform == 'win32':
        loop = asyncio.SelectorEventLoop()
        asyncio.set_event_loop(loop)
    else:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
    loop.run_until_complete(start_server_lifecycle())
    
def start_yt_dlp():
    VideoDownloaderApp(main_root,'',None,'')

def on_systray_click_enable_vdd():
    global enable_vdd
    global systray
    devices_ids, current_status = get_vdd_devices()
    enable_device = not current_status
    error_message = t('Not able to enable Virtual Screen Make sure you installed the driver.') if enable_device else t('Not able to disable Virtual Screen, try to disable it from Device manager.')
    if not devices_ids:
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=error_message)
        return
    try:
        action = 'Enable-PnpDevice' if enable_device else 'Disable-PnpDevice'
        cmd = ''
        if 'Disable-PnpDevice' in action:
            for device_id in devices_ids:
                cmd = f'{cmd}Get-PnpDevice -InstanceId \\"{device_id}\\" | Disable-PnpDevice -Confirm:$false;'
        else:
            cmd = f'Get-PnpDevice -InstanceId \\"{devices_ids[0]}\\" | Enable-PnpDevice -Confirm:$false;'
        commands = f'-NoProfile -ExecutionPolicy Bypass -Command "{cmd}"'
        process_info = shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, fMask=64)
        h_process = process_info.get('hProcess')
        if h_process:
            win32event.WaitForSingleObject(h_process, 60000)
            h_process.Close()
        else:
            time.sleep(2)
        enable_vdd = get_vdd_status()
        systray.update_menu()
    except:
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=error_message)

def preserve_namespaces(element):
    if 'ArrayOfString' in element.tag:
        element.set('xmlns:xsd', 'http://www.w3.org/2001/XMLSchema')
        element.set('xmlns:xsi', 'http://www.w3.org/2001/XMLSchema-instance')
        
def on_systray_click_patch_settings():
    import html
    global main_root
    settings_is_changed = False
    CustomMessageBox(main_root,title=t('Info'),message=t('PATCH_SETTINGS'))
    response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to patch vMix settings?'))
    if response:
        folders = []
        config_file_name = []
        folders.append(r'%USERPROFILE%\\AppData\\Local\\StudioCoast_Pty_Ltd\\vMix64*\\*')
        folders.append(r'%ALLUSERSPROFILE%\\vMix\\settingbackups')
        config_file_name.append('user.config')
        config_file_name.append('current.config')
        
        for i in range(2):
            pattern = os.path.expandvars(folders[i])
            matches_folders = glob.glob(pattern)
            if matches_folders:
                for folder_path in matches_folders:
                    config_files = glob.glob(os.path.join(folder_path, config_file_name[i]))
                    for config_file in config_files:
                        try:
                            with open(config_file, 'r', encoding='utf-8') as file:
                                xmlDoc = ET.ElementTree(ET.fromstring(file.read().strip()))
                                xml_root = xmlDoc.getroot()
                        except Exception as e:
                            CustomMessageBox(main_root,msg_type='error',title=t('Error'),message=f'{config_file}\n{e}')
                            continue
                        OutputsExternal = '&lt;VirtualFrameRate&gt;333667&lt;/VirtualFrameRate&gt;&lt;VirtualFrameRateInterlaced&gt;0&lt;/VirtualFrameRateInterlaced&gt;&lt;ExternalFrameRate&gt;333667&lt;/ExternalFrameRate&gt;&lt;ExternalFrameRateInterlaced&gt;0&lt;/ExternalFrameRateInterlaced&gt;&lt;Overlay0&gt;1&lt;/Overlay0&gt;&lt;Overlay1&gt;1&lt;/Overlay1&gt;&lt;Overlay2&gt;1&lt;/Overlay2&gt;&lt;Overlay3&gt;1&lt;/Overlay3&gt;&lt;Overlay4&gt;1&lt;/Overlay4&gt;&lt;Overlay5&gt;1&lt;/Overlay5&gt;&lt;Overlay6&gt;1&lt;/Overlay6&gt;&lt;Overlay7&gt;1&lt;/Overlay7&gt;&lt;Overlay8&gt;1&lt;/Overlay8&gt;&lt;Overlay9&gt;1&lt;/Overlay9&gt;&lt;Overlay10&gt;1&lt;/Overlay10&gt;&lt;Overlay11&gt;1&lt;/Overlay11&gt;&lt;Overlay12&gt;1&lt;/Overlay12&gt;&lt;Overlay13&gt;1&lt;/Overlay13&gt;&lt;Overlay14&gt;1&lt;/Overlay14&gt;&lt;Overlay15&gt;1&lt;/Overlay15&gt;&lt;Input&gt;0&lt;/Input&gt;&lt;Mix&gt;0&lt;/Mix&gt;&lt;Display&gt;0&lt;/Display&gt;&lt;SRTEnabled&gt;0&lt;/SRTEnabled&gt;&lt;ExternalSize&gt;1920x1080&lt;/ExternalSize&gt;&lt;VirtualSize&gt;1280x720&lt;/VirtualSize&gt;&lt;ExternalDevice&gt;&lt;/ExternalDevice&gt;&lt;ExternalAudioDevice&gt;&lt;/ExternalAudioDevice&gt;&lt;ExternalAudioDelay&gt;0&lt;/ExternalAudioDelay&gt;&lt;Virtual&gt;1&lt;/Virtual&gt;&lt;External&gt;0&lt;/External&gt;&lt;ExternalPort&gt;0&lt;/ExternalPort&gt;&lt;ExternalAudioChannel&gt;0&lt;/ExternalAudioChannel&gt;&lt;ExternalAlphaChannel&gt;0&lt;/ExternalAlphaChannel&gt;&lt;VirtualUseStreaming&gt;1&lt;/VirtualUseStreaming&gt;&lt;ExternalUseDisplay&gt;1&lt;/ExternalUseDisplay&gt;'
                        settings_elments = {
                            'ProcessPriority':'128',
                            'OutputHideCursor':'True',
                            'OutputAlwaysOnTop':'True',
                            'VideoRenderer':'1',
                            'HighPerformanceOutput':'True',
                            'WebServerPort':'8088',
                            'WebServerEnabled':'True',
                            'ScreenSettings':'&lt;Screen0&gt;1&lt;/Screen0&gt;&lt;OutputHideCursor0&gt;1&lt;/OutputHideCursor0&gt;&lt;OutputAlwaysOnTop0&gt;1&lt;/OutputAlwaysOnTop0&gt;',
                            'OutputsExternal':OutputsExternal,
                            'OutputsExternal2':OutputsExternal,
                            'OutputsExternal3':OutputsExternal,
                            'OutputsExternal4':OutputsExternal
                        }
                        target_parent = xml_root.find(".//vMix.My.MySettings")
                        if target_parent is None:
                            continue
                        for key, value in settings_elments.items():
                            elm = xml_root.find(f".//setting[@name='{key}']")
                            if elm is not None:
                                value_elm = elm.find('value')
                                if value_elm is None:
                                    value_elm = ET.SubElement(elm, 'value')
                                value_elm.text = html.unescape(value)
                            else:
                                ET.SubElement(ET.SubElement(target_parent, 'setting', {'name': key, 'serializeAs': 'String'}), 'value').text = html.unescape(value)
                                ET.indent(xml_root, space="    ", level=0)
                        ffmpeg_extensions = xml_root.find(".//setting[@name='FFMpegExtensions']")
                        if ffmpeg_extensions is not None:
                            array_of_string = ffmpeg_extensions.find('.//ArrayOfString')
                            if array_of_string is not None:
                                array_of_string.clear()
                                preserve_namespaces(array_of_string)
                                new_string = ET.SubElement(array_of_string, 'string').text = '*.here'

                        my_settings = target_parent
                        MpegVideoDecoder = my_settings.find(".//setting[@name='MpegVideoDecoder']")
                        if MpegVideoDecoder is not None:
                            my_settings.remove(MpegVideoDecoder)
                        MpegAudioDecoder = my_settings.find(".//setting[@name='MpegAudioDecoder']")
                        if MpegAudioDecoder is not None:
                            my_settings.remove(MpegAudioDecoder)
                        H264VideoDecoder = my_settings.find(".//setting[@name='H264VideoDecoder']")
                        if H264VideoDecoder is not None:
                            my_settings.remove(H264VideoDecoder)
                            
                        for array in xml_root.findall('.//ArrayOfString'):
                            preserve_namespaces(array)
                        try:
                            with open(config_file, 'w', encoding='utf-8') as file:
                                file.write('<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(xml_root, encoding='unicode'))
                                settings_is_changed = True
                        except Exception as e:
                            CustomMessageBox(main_root,msg_type='error',title=t('Error'),message=f'{config_file}\n{e}')
        if settings_is_changed:
            CustomMessageBox(main_root,title=t('Info'),message=t('Settings file patched successfully please restart vMix to take affect.'))

def vmix_thread(key_pressed):
    windows = []
    windows = get_windows_by_process(vmix_process_name)
    if len(windows)==0:return
    
    page = f'http://127.0.0.1:{str(vmix_port)}/api/'
    try:
        response = requests.get(page,timeout=0.5)
    except:
        CustomMessageBox(main_root, wait=False, msg_type='error', title=t('Error'),message=t('Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is') + f' {str(vmix_port)}\n' + t('If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.'))
        return
    try:
        xmlDoc = ET.fromstring(response.text)
    except ET.ParseError:
        return
    activeNode = xmlDoc.find('./active')
    previewNode = xmlDoc.find('./preview')
    
    if activeNode is None or not activeNode.text:
        return
    active_text = activeNode.text
    preview_text = previewNode.text if previewNode is not None and previewNode.text else ''
    calls = []
    call_functions = options[vmix_process_name]['keys'][key_pressed]['call_functions']
    for call_function in call_functions[(modifier if modifier in call_functions else '')]:
        if call_function['call_only_if_vmix_foreground'] :
            try:
                active_window_hwnd = win32gui.GetForegroundWindow()
                active_process_name = psutil.Process(win32process.GetWindowThreadProcessId(active_window_hwnd)[1]).name().lower()
                active_process_title = win32gui.GetWindowText(active_window_hwnd).lower()
                active_class_name = win32gui.GetClassName(active_window_hwnd).lower()
            except Exception:
                continue
            if (active_process_name != vmix_process_name or not any(keyword in active_process_title for keyword in options[vmix_process_name]['window_title_contain']) or not any(keyword in active_class_name for keyword in options[vmix_process_name]['window_class_contain'])):
                continue
        arguments = ''
        for key, value in call_function.items():
            if (key=='function_name' or key=='call_same_function_to_layers_input' or key=='call_only_if_vmix_foreground'):continue
            arguments = arguments + f'&{key}={str(value).replace("active",active_text).replace("preview",preview_text)}'
        send = f'http://127.0.0.1:{str(vmix_port)}/api/?Function={call_function["function_name"]}{arguments}'
        try:
            if send not in calls:
                response = requests.get(send, timeout=0.2)
                calls.append(send)
        except:
            continue
        if call_function['call_same_function_to_layers_input']:
            inputNode = xmlDoc.find(f'./inputs/input[@number=\'{active_text}\']')
            if inputNode is None:
                continue
            for overlayNode in inputNode.findall('overlay'):
                overlay_input = xmlDoc.find(f'./inputs/input[@key=\'{overlayNode.get("key")}\']')
                if overlay_input is None or overlay_input.get("number") is None:
                    continue
                input_num = overlay_input.get("number")
                arguments = ''
                for key, value in call_function.items():
                    if (key=='function_name' or key=='call_same_function_to_layers_input' or key=='call_only_if_vmix_foreground'):continue
                    if key=='input': arguments = arguments + f'&{key}={input_num}'
                    else:
                        arguments = arguments + f'&{key}={str(value).replace("active",active_text).replace("preview",preview_text)}'
                send = f'http://127.0.0.1:{str(vmix_port)}/api/?Function={call_function["function_name"]}{arguments}'
                try:
                    if send not in calls:
                        response = requests.get(send, timeout=0.2)
                        calls.append(send)
                except:
                    continue

def should_suppress_key(key_pressed):
    with suppress(Exception):
        key_options = options[vmix_process_name]['keys'].get(key_pressed)
        if key_options and 'call_functions' in key_options:
            call_functions = key_options['call_functions']
            tmp_mod = modifier if modifier in call_functions else ''
            if call_functions[tmp_mod][0]['call_only_if_vmix_foreground']:
                if get_foreground_process_name() != vmix_process_name:
                    return False
    if foreground_blocks_injection():
        return False
    return True

def on_key_press(key_pressed):
    if key_pressed in options[vmix_process_name]['keys']:
        call_functions = options[vmix_process_name]['keys'][key_pressed]['call_functions']
        tmp_mod = modifier if modifier in call_functions else ''
        if call_functions[tmp_mod][0]['call_only_if_vmix_foreground']:
            if get_foreground_process_name()!=vmix_process_name:
                return True
    
    active_control_hwnd = 0
    with suppress(Exception):
        target_thread_id, target_process_id = win32process.GetWindowThreadProcessId(win32gui.GetForegroundWindow())
        AttachThreadInput(threading.current_thread().native_id, target_thread_id, True)
        try:
            active_control_hwnd = win32gui.GetFocus()
        finally:
            AttachThreadInput(threading.current_thread().native_id, target_thread_id, False)
    thread = threading.Thread(target=on_key_press_thread, args=(key_pressed,active_control_hwnd), daemon=True)
    thread.start()
    return False

def restart_inputs(key_pressed):
    windows = []
    windows = get_windows_by_process(vmix_process_name)
    if len(windows)==0:
        return False
    page = f'http://127.0.0.1:{str(vmix_port)}/api/'
    try:
        response = requests.get(page, timeout=0.5)
    except:
        CustomMessageBox(main_root, wait=False, msg_type='error', title=t('Error'),message=t('Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is') + f' {str(vmix_port)}\n' + t('If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.'))
        return False
    try:
        xmlDoc = ET.fromstring(response.text)
    except ET.ParseError:
        return False
    for input_element in xmlDoc.findall("./inputs/input"):
        key = input_element.get('key')
        if key:
            try:
                response = requests.get(f'http://127.0.0.1:{str(vmix_port)}/api/?Function=pause&input={key}', timeout=0.4)
                time.sleep(0.05)
                response = requests.get(f'http://127.0.0.1:{str(vmix_port)}/api/?Function=Restart&Input={key}', timeout=0.4)
            except:
                continue
    return True

def restart_inputs_exclude(key_pressed):
    windows = []
    windows = get_windows_by_process(vmix_process_name)
    if len(windows)==0:
        return
    page = f'http://127.0.0.1:{str(vmix_port)}/api/'
    try:
        response = requests.get(page, timeout=0.5)
    except:
        CustomMessageBox(main_root, wait=False, msg_type='error', title=t('Error'),message=t('Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is') + f' {str(vmix_port)}\n' + t('If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.'))
        return
        
    exlude_list = []
    try:
        xmlDoc = ET.fromstring(response.text)
    except ET.ParseError:
        return
    
    active_number_node = xmlDoc.find('./active')
    
    if active_number_node is not None and active_number_node.text:
        active_node = xmlDoc.find(f'./inputs/input[@number=\'{active_number_node.text}\']')
        if active_node is not None:
            exlude_list.append(active_node.get('key'))
            for overlayNode in active_node.findall('overlay'):
                exlude_list.append(overlayNode.get('key'))
            
    for input_element in xmlDoc.findall("./inputs/input"):
        key = input_element.get('key')
        if key:
            if key in exlude_list:
                continue
            try:
                response = requests.get(f'http://127.0.0.1:{str(vmix_port)}/api/?Function=pause&input={key}', timeout=0.4)
                time.sleep(0.05)
                response = requests.get(f'http://127.0.0.1:{str(vmix_port)}/api/?Function=Restart&Input={key}', timeout=0.4)
            except:
                continue
    return True
    
def on_key_press_thread(key_pressed,active_control_hwnd):
    global modifier
    
    active_window_hwnd = win32gui.GetForegroundWindow()
    active_process_name = get_foreground_process_name()
    active_window_title = ''
    active_window_class = ''
    with suppress(Exception):
        active_window_title = win32gui.GetWindowText(active_window_hwnd).lower()
        active_window_class = win32gui.GetClassName(active_window_hwnd).lower()
    
    windows = []
    processes_found = []
    classes_found = []
    list_of_hwnd__we_sent_key_stroks = []
    
    for key, value in options.items():
        if((key!='foreground') and (key_pressed not in value['keys'])):continue
        if ((key==vmix_process_name and not value['call_functions'] and not value['send_key_stroks_to_vmix']) or (key!=vmix_process_name and not value['enable'])):
            continue
        elif key==vmix_process_name and value['call_functions']:
            thread = threading.Thread(target=vmix_thread, args=(key_pressed,), daemon=True)
            thread.start()
            if not value['send_key_stroks_to_vmix']:
                continue
        if key!='foreground':
            windows = get_windows_by_process(key)
        else:
            if active_window_hwnd in list_of_hwnd__we_sent_key_stroks:
                continue
            if foreground_blocks_injection(active_window_hwnd):
                continue
            windows.clear()
            windows.append({
                'hwnd': active_window_hwnd,
                'active_control_hwnd':active_control_hwnd or active_window_hwnd,
                'class_name':active_window_class,
                'title': active_window_title
            })
        if len(windows)>0:
            if key!='foreground': processes_found.append(key)
            for window in windows:
                with suppress(Exception):
                    classes_found.append(window['class_name'])
                    if 'window_title_contain' in value and len(value['window_title_contain'])>0:
                        if not any(keyword in window['title'] for keyword in value['window_title_contain']):
                            continue
                        else:
                            if 'window_title_not_contain' in value and len(value['window_title_not_contain'])>0:
                                if any(keyword in window['title'] for keyword in value['window_title_not_contain']):
                                    continue
                    if 'window_class_contain' in value and len(value['window_class_contain'])>0:
                        if not any(keyword in window['class_name'] for keyword in value['window_class_contain']):
                            continue
                    if 'need_to_activate' in value and value['need_to_activate']:
                        if len(set(processes_found).intersection(set(value['dont_activate_if_process_exist']))) == 0 and len(set(classes_found).intersection(set(value['dont_activate_if_window_class_exist']))) == 0:
                            if window['hwnd'] != win32gui.GetForegroundWindow():
                                for i in range(2):
                                    with suppress(Exception):
                                        win32gui.SetForegroundWindow(window['hwnd'])
                                        time.sleep(0.05)
                    if key=='foreground':
                        key_code1 = key_codes[key_pressed.split('+',1)[0]] if key_pressed!='+' else key_codes['plus']
                        try:key_code2 = key_codes[key_pressed.split('+',1)[1]]
                        except:key_code2=None
                    elif key==vmix_process_name:
                        if 'send_key_stroks_to_vmix' in value['keys'][key_pressed]:
                            key_code1 = key_codes[value['keys'][key_pressed]['send_key_stroks_to_vmix'][(modifier if modifier in value['keys'][key_pressed]['send_key_stroks_to_vmix'] else '')]] if key_pressed in value['keys'] else key_codes[(key_pressed.split('+')[0] if key_pressed!='+' else 'plus')]
                            try:key_code2 = key_codes[value['keys'][key_pressed]['send_key_stroks_to_vmix'][(modifier if modifier in value['keys'][key_pressed]['send_key_stroks_to_vmix'] else '')]] if key_pressed in value['keys'] else key_codes[key_pressed.split('+')[1]]
                            except:key_code2=None
                        else:
                            key_code1 = key_codes[key_pressed.split('+',1)[0]] if key_pressed!='+' else key_codes['plus']
                            try:key_code2 = key_codes[key_pressed.split('+',1)[1]]
                            except:key_code2=None
                    else:
                        key_code1 = key_codes[value['keys'][key_pressed][(modifier if modifier in value['keys'][key_pressed] else '')]] if key_pressed in value['keys'] else key_codes[(key_pressed.split('+')[0] if key_pressed!='+' else 'plus')]
                        try:key_code2 = key_codes[value['keys'][key_pressed][(modifier if modifier in value['keys'][key_pressed] else '')]] if key_pressed in value['keys'] else key_codes[key_pressed.split('+')[1]]
                        except:key_code2=None
                    if key_code1==key_code2:key_code2=None
                    if key=='foreground' and window['class_name'] == 'podiumparent' and active_process_name=='powerpnt.exe':continue
                    win32gui.PostMessage(window['hwnd'] if key!='foreground' else window['active_control_hwnd'], win32con.WM_KEYDOWN, key_code1, make_lparam(key_code1, MapVirtualKey(key_code1, 0)))
                    if key_code2 is not None:
                        win32gui.PostMessage(window['hwnd'] if key!='foreground' else window['active_control_hwnd'], win32con.WM_KEYDOWN, key_code2, make_lparam(key_code2, MapVirtualKey(key_code2, 0)))
                    time.sleep(0.05)
                    list_of_hwnd__we_sent_key_stroks.append(window['hwnd'])
                    if value['send_wm_keyup_also']:
                        if key_code2 is not None:
                            win32gui.PostMessage(window['hwnd'] if key!='foreground' else window['active_control_hwnd'], win32con.WM_KEYUP, key_code2, make_lparam(key_code2, MapVirtualKey(key_code2, 0), previous_state=1, transition=1))
                        win32gui.PostMessage(window['hwnd'] if key!='foreground' else window['active_control_hwnd'], win32con.WM_KEYUP, key_code1, make_lparam(key_code1, MapVirtualKey(key_code1, 0), previous_state=1, transition=1))
                    time.sleep(0.05)
                    if 'make_sure_its_always_on_top' in value and value['make_sure_its_always_on_top']:
                        with suppress(Exception):
                            win32gui.SetWindowPos(window['hwnd'],win32con.HWND_TOPMOST,0, 0, 0, 0,win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)
                    if 'send_keys_to_first_match' in value and value['send_keys_to_first_match']:
                        break
                    
    return False
    
def get_windows_by_pid(target_process_pid):
    windows = []
    
    def callback(hwnd, extra):
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        
        with suppress(Exception):
            if target_process_pid == pid:
                class_name = win32gui.GetClassName(hwnd)
                window_title = win32gui.GetWindowText(hwnd)
                windows.append({
                    'hwnd': hwnd,
                    'pid': pid,
                    'class_name': class_name.lower(),
                    'title': window_title.lower(),
                })
        return True
    
    win32gui.EnumWindows(callback, None)
    return windows
    
def get_windows_by_process(target_process_name):
    windows = []
    
    def callback(hwnd, extra):
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        
        with suppress(Exception):
            process = psutil.Process(pid)
            if process.name().lower() == target_process_name.lower():
                class_name = win32gui.GetClassName(hwnd)
                window_title = win32gui.GetWindowText(hwnd)
                windows.append({
                    'hwnd': hwnd,
                    'pid': pid,
                    'class_name': class_name.lower(),
                    'title': window_title.lower(),
                    'process_path': process.exe().lower(),
                })
        return True
    
    win32gui.EnumWindows(callback, None)
    return windows

def lowercase_dict_keys_and_values(data):
    if isinstance(data, dict):
        new_dict = {}
        for key, value in data.items():
            new_key = key.lower() if isinstance(key, str) else key
            new_value = lowercase_dict_keys_and_values(value)
            new_dict[new_key] = new_value
        return new_dict
    elif isinstance(data, list):
        return [lowercase_dict_keys_and_values(item) for item in data]
    elif isinstance(data, str):
        return data.lower()
    else:
        return data
        
options = lowercase_dict_keys_and_values(options)

class CustomMessageBox:
    def __init__(self, parent, wait=True, msg_type='info', title='Message', message='', button_text='OK', _font=None, wrap=80, ontop=True, on_close=None):
        from tkinter import font as tkfont
        self.on_close = on_close
        self.top = None
        if main_root is not None and not is_main_thread():
            closed = threading.Event()
            def show():
                try:
                    target_parent = parent
                    if target_parent is None or not target_parent.winfo_exists():
                        target_parent = main_root
                    CustomMessageBox(target_parent, wait=False, msg_type=msg_type, title=title, message=message, button_text=button_text, _font=_font, wrap=wrap, ontop=ontop, on_close=closed.set)
                except Exception:
                    closed.set()
                    traceback.print_exc()
            run_on_ui(show)
            if wait:
                closed.wait()
            return
        if parent is not None:
            with suppress(Exception):
                if not parent.winfo_exists():
                    parent = main_root
        message = '' if message is None else str(message)
        self.top = tk.Toplevel(parent)
        self.top.protocol('WM_DELETE_WINDOW', self.close)
        self.top.bind('<Destroy>', self.on_destroy)
        self.top.withdraw()
        self.top.attributes('-topmost', ontop)
        self.top.title(title)
        self.top.iconphoto(False, ImageTk.PhotoImage(icon))
        self.top.resizable(False, False)
        
        main_frame = tk.Frame(self.top, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.X)
        font = (font_family,font_size,font_weight) if _font is None else _font
        icon_symbol, icon_color = self.get_icon_properties(msg_type)
        icon_font = tkfont.Font(family=font[0], size=26, weight='bold')
        icon_label = tk.Label(
            content_frame,
            text=icon_symbol,
            font=icon_font,
            fg=icon_color,
            bg=main_frame.cget('bg')
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.wrap = wrap

        text_width = wrap if wrap else min(max([len(line) for line in message.split('\n')] + [20]), 200)
        self.msg_label = tk.Text(content_frame, font=font, width=text_width,
            wrap=('word' if wrap else 'none'),
            bg=main_frame.cget('bg'),
            padx=5, pady=5,
            relief='flat', borderwidth=0, highlightthickness=0
        )
        self.msg_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.msg_label.insert('1.0', message)
        self.resize_height()
        self.msg_label.bind('<Button-3>', right_click_menu)
        self.msg_label.config(state='disabled')

        close_btn = ttk.Button(main_frame,text=button_text,command=self.close)
        close_btn.pack(pady=(10, 0))

        self.top.deiconify()
        self.top.update_idletasks()
        
        width = self.top.winfo_width()
        height = self.top.winfo_height()
        
        screen_width = self.top.winfo_screenwidth()
        screen_height = self.top.winfo_screenheight()
        self.top.geometry(f'+{(screen_width-width)//2}+{(screen_height-height)//2}')
        if wait:
            self.top.wait_window(self.top)
        
    def resize_height(self, event=None):
        import math
        chars = self.msg_label.get('1.0', 'end-1c')
        if not chars:
            self.msg_label.config(height=1)
            return
        if self.wrap:
            total_lines = sum(
                max(1, math.ceil(len(line) / self.wrap)) for line in chars.split('\n')
            ) + 1
        else:
            total_lines = len(chars.split('\n')) + 1
        self.msg_label.config(height=total_lines)
            
    def get_icon_properties(self, msg_type):
        icons_s = {
            'info': ('✔', 'blue'),
            'warning': ('⚠', 'orange'),
            'error': ('✖', 'red'),
            'question': ('❓', 'green')
        }
        return icons_s.get(msg_type.lower(), ('✔', 'blue'))
    
    def center_window(self):
        self.top.update_idletasks()
        width = self.top.winfo_width()
        height = self.top.winfo_height()
        
        screen_width = self.top.winfo_screenwidth()
        screen_height = self.top.winfo_screenheight()
        
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2) - 20
        
        self.top.geometry(f'+{x}+{y}')
        
    def on_destroy(self, event=None):
        if event is not None and event.widget is not self.top:
            return
        if self.on_close is not None:
            callback = self.on_close
            self.on_close = None
            callback()

    def close(self):
        with suppress(Exception):
            self.top.grab_release()
        with suppress(Exception):
            self.top.destroy()
        self.on_destroy()
        
class fullscreen_window:
    def __init__(self, root):
        global old_all_monitors
        self.controls_list = {}
        self.font = (font_family,font_size,font_weight)
        self.settings = {}
        self.root = tk.Toplevel(root)
        self.root.withdraw()
        self.root.iconphoto(False, ImageTk.PhotoImage(icon))
        self.root.title(t('Fullscreen'))

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        window_width = 1066
        window_height = 600
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2) - 20
        self.root.geometry(f'{window_width}x{window_height}+{x}+{y}')

        self.root.configure(bg='#2d2d2d')
        self.root.resizable(False, False)
        self.main_frame = ttk.Frame(self.root, padding='0')
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        all_monitors = get_all_screens_connected()
        if all_monitors != old_all_monitors:
            old_all_monitors = copy.deepcopy(all_monitors)

        self.create_widgets()
        
    def is_duplicate(self):
        u = ctypes.windll.user32
        paths, modes, topology = ctypes.c_uint32(), ctypes.c_uint32(), ctypes.c_uint32()
        u.GetDisplayConfigBufferSizes(4, ctypes.byref(paths), ctypes.byref(modes))
        path_buf = ctypes.create_string_buffer(72 * paths.value)
        mode_buf = ctypes.create_string_buffer(64 * modes.value)
        u.QueryDisplayConfig(4, ctypes.byref(paths), path_buf, ctypes.byref(modes), mode_buf, ctypes.byref(topology))
        return topology.value == 2
        
    def fullscreen(self,in_device,monitor_name):
        global fullscreen_ffplay
        global old_all_monitors
        
        windows = get_windows_by_process(vmix_process_name)
        if len(windows)==0:
            CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('vMix is not running.'))
            return
        if monitor_name in fullscreen_ffplay:
            with suppress(Exception):
                os.kill(fullscreen_ffplay[monitor_name]['process'].pid,signal.SIGINT)
            del fullscreen_ffplay[monitor_name]
        if in_device != t('None'):
            stretch = False
            if t('Main Output') in in_device:vmix_in_device = 'vMix Video'
            if t('Output 2') in in_device:vmix_in_device = 'vMix Video External 2'
            if t('Output 3') in in_device:vmix_in_device = 'vMix Video External 3'
            if t('Output 4') in in_device:vmix_in_device = 'vMix Video External 4'
            if t('Stretch it') in in_device:stretch=True
            for monitor in old_all_monitors:
                if monitor['name'] == monitor_name:
                    try:
                        refresh_path()
                        tmp_process = subprocess.Popen(f'ffplay.exe -hide_banner -loglevel error -nostats -f dshow -i "video={vmix_in_device}" -left {monitor["x"]} -top {monitor["y"]} -x {monitor["width"]} -y {monitor["height"]} -fs -noborder -alwaysontop' + (f' -vf "scale={monitor["width"]}:{monitor["height"]}"' if stretch else ''), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
                        time.sleep(0.5)
                        with suppress(Exception):
                            stdout, stderr = tmp_process.communicate(timeout=1)
                            if stderr:
                                CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=stderr)
                                return
                        fullscreen_ffplay[monitor['name']]={'process':tmp_process,'last_seen':int(time.time()),'in_device':in_device}
                        parent = psutil.Process(fullscreen_ffplay[monitor_name]['process'].pid)
                        children = parent.children(recursive=True)
                        windows = [parent]+children
                        for window in windows:
                            wins = get_windows_by_pid(window.pid)
                            for win in wins:
                                style = win32gui.GetWindowLong(win['hwnd'], win32con.GWL_EXSTYLE)
                                win32gui.SetWindowLong(win['hwnd'], win32con.GWL_EXSTYLE, style | win32con.WS_EX_TOOLWINDOW)
                    except FileNotFoundError:
                        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('ffmpeg is not installed. Please install ffmpeg from Tools to install submenu.'))
                    except Exception as e:
                        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=e)
                    return
    def option_click(self,event,moniter_name):
        selected_value = event.widget.get() 
        self.fullscreen(selected_value,moniter_name)
        
    def redirect_scroll(self, event):
        return 'break'
        
    def create_widgets(self):
        if not self.root.winfo_exists():
            return
        for widget in self.root.winfo_children():
            if widget is not self.main_frame:
                widget.destroy()
        self.controls_list = {}
        global fullscreen_ffplay
        global old_all_monitors
        if not old_all_monitors:
            self.root.deiconify()
            return
        
        min_x = min(s['x'] for s in old_all_monitors)
        min_y = min(s['y'] for s in old_all_monitors)
        max_x = max(s['x'] + s['width'] for s in old_all_monitors)
        max_y = max(s['y'] + s['height'] for s in old_all_monitors)

        total_width = max(max_x - min_x, 1)
        total_height = max(max_y - min_y, 1)

        max_allowed_w = 966
        max_allowed_h = 500

        scale_x = max_allowed_w / total_width
        scale_y = max_allowed_h / total_height
        scale = min(scale_x, scale_y)

        self.root.update_idletasks()
        window_width = self.root.winfo_width()
        window_height = self.root.winfo_height()
        
        if window_width <= 1: window_width = 1066 
        if window_height <= 1: window_height = 600

        scaled_layout_w = int(total_width * scale)
        scaled_layout_h = int(total_height * scale)

        margin_x = int((window_width - scaled_layout_w) / 2)
        margin_y = int((window_height - scaled_layout_h) / 2)
        
        tk.Label(self.root, text=t('External Output\'s must be enabled from settings window, Then click "External" button on vMix\'s main window at the bottom.'), font=(font_family,10,'bold'), fg="red", bg="yellow").place(x=5, y=5)
        
        combo_options = [t('None'), t('Main Output'), t('Output 2'), t('Output 3'), t('Output 4'), f'{t("Main Output")} ({t("Stretch it")})', f'{t("Output 2")} ({t("Stretch it")})', f'{t("Output 3")} ({t("Stretch it")})', f'{t("Output 4")} ({t("Stretch it")})']
        
        for screen in old_all_monitors:
            local_x = int((screen['x'] - min_x) * scale) + margin_x
            local_y = int((screen['y'] - min_y) * scale) + margin_y
            local_w = int(screen['width'] * scale)
            local_h = int(screen['height'] * scale)
            
            self.screen_box = tk.Frame(
                self.root, 
                bg='#ff4d4d',
                highlightbackground='#b30000', 
                highlightthickness=2
            )
            self.screen_box.place(x=local_x, y=local_y, width=local_w, height=local_h)

            self.screen_box.grid_columnconfigure(0, weight=1)
            self.screen_box.grid_rowconfigure(0, weight=1)
            self.screen_box.grid_rowconfigure(1, weight=0)
            self.screen_box.grid_rowconfigure(2, weight=1)
            self.screen_box.grid_rowconfigure(3, weight=0)

            self.lbl = tk.Label(
                self.screen_box, 
                text=f'{screen["name_string"]}\n{screen["monitor_name"]}\n({screen["width"]}x{screen["height"]}){("\n" + t("Primary")) if screen["is_primary"] else ""}', 
                bg='#ff4d4d', 
                fg='white',
                font=(self.font[0], 9, 'bold'),
                justify='center'
            )
            self.lbl.grid(row=1, column=0, sticky='ew', padx=5)
            
            self.controls_list[f'combobox_{screen["name"]}'] = ttk.Combobox(self.screen_box, values=combo_options, state='readonly')
            if screen['name'] in fullscreen_ffplay:
                self.controls_list[f'combobox_{screen["name"]}'].set(fullscreen_ffplay[screen['name']]['in_device'])
            else:
                self.controls_list[f'combobox_{screen["name"]}'].set(combo_options[0])
                
            self.controls_list[f'combobox_{screen["name"]}'].grid(row=3, column=0, sticky='ew', pady=(0, 10), padx=10)
            self.controls_list[f'combobox_{screen["name"]}'].bind('<<ComboboxSelected>>', lambda event, moniter_name=screen['name']: self.option_click(event, moniter_name))
            self.controls_list[f'combobox_{screen["name"]}'].bind("<MouseWheel>", self.redirect_scroll)
            
        self.root.update_idletasks()
        self.root.minsize(
            self.main_frame.winfo_reqwidth() + 10,
            self.main_frame.winfo_reqheight() + 10
        )
        self.root.deiconify()
        if self.is_duplicate():
            CustomMessageBox(main_root, msg_type='warning', title=t('Warning'),message=t('The screens are in duplicate mode, Change the mode to extend.'))
            
def save_pdf(import_vmix, srcfile, target_folder, dpi, rotation, flip_h, flip_v, result_queue):
    try:
        import pymupdf
    except:
        process = subprocess.Popen([
            'powershell.exe', 
            '-Command',
            '''
            Write-host "`nvMix Helper. Starting Installation of Microsoft Visual C++ 2015-2022 x64"
            $vcRedistUrl = "https://aka.ms/vs/17/release/vc_redist.x64.exe"
            $installerPath = "$env:TEMP\\vc_redist.x64.exe"
            try {
                Invoke-WebRequest -Uri $vcRedistUrl -OutFile $installerPath -UseBasicParsing -ErrorAction Stop
                Start-Process -FilePath $installerPath -ArgumentList "/passive", "/norestart" -Wait
                Remove-Item $installerPath -Force
            }
            catch {
                Write-Error "Failed to install VC++ Redistributable:" $_.Exception.Message
                exit 1
            }
            '''
        ], creationflags=subprocess.CREATE_NEW_CONSOLE)
        process.wait()
        try:
            import pymupdf
        except Exception as e:
            result_queue.put(f"Error: {str(e)}")
            return
    try:
        doc = pymupdf.open(srcfile)
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)
            
        mat = pymupdf.Matrix(int(dpi) / 72, int(dpi) / 72)
        if rotation == '90': mat = mat * pymupdf.Matrix(0, 1, -1, 0, 0, 0)
        elif rotation == '180': mat = mat * pymupdf.Matrix(-1, 0, 0, -1, 0, 0)
        elif rotation == '270': mat = mat * pymupdf.Matrix(0, -1, 1, 0, 0, 0)
            
        if flip_h or flip_v:
            mat = mat * pymupdf.Matrix((-1 if flip_h else 1), 0, 0, (1 if flip_h and not flip_v else -1), 0, 0)

        total_pages = len(doc)
        for page_num in range(total_pages):
            result_queue.put(f'{str(round((((page_num+1)/total_pages)*100),1))}%')
            page = doc.load_page(page_num)
            pix = page.get_pixmap(matrix=mat)
            
            output_image_path = os.path.join(target_folder, f'page_{(page_num+1):04d}.png')
            pix.save(output_image_path)
            
            pix = None
            page = None
            
            if page_num % 5 == 0:
                pymupdf.TOOLS.store_shrink(100)
                gc.collect()
                
        doc.close()
        pymupdf.TOOLS.store_shrink(100)
        if import_vmix:
            try:
                response = requests.get(f'http://127.0.0.1:{str(vmix_port)}/api/', params={'Function': 'AddInput', 'Value': f'Photos|{target_folder}'}, timeout=2)
                response.raise_for_status()
            except Exception:
                result_queue.put('Error: ' + t('Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is') + f' {str(vmix_port)}')
                return
        result_queue.put('DONE')
    except Exception as e:
        result_queue.put(f"Error: {str(e)}")

def center_window(window):
    window.update_idletasks()
    
    width = window.winfo_width()
    height = window.winfo_height()
    
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2) - 20
    
    window.geometry(f"{width}x{height}+{x}+{y}")
    
class pdf2png_window:  
    def on_drop_files(self,hwnd, msg, wp, lp):
        if msg == WM_DROPFILES:
            length = shell32.DragQueryFileW(wp, 0, None, 0)
            buffer = ctypes.create_unicode_buffer(length + 1)
            shell32.DragQueryFileW(wp, 0, buffer, length + 1)
            shell32.DragFinish(wp)
            self.settings['entry_file'].set(buffer.value)
            self.settings['entry_folder'].set(get_windows_path('Desktop') + '\\' + Path(buffer.value).stem)
            return 0
        return user32.CallWindowProcW(self.original_wndproc, hwnd, msg, wp, lp)
        
    def __init__(self, root):
        self.controls_list = {}
        self.initialdir_in = os.path.expanduser('~')
        self.initialdir_out = get_windows_path('Desktop') + '\\'
        self.font = (font_family,font_size,font_weight)
        self.settings = {}
        self.root = tk.Toplevel(root)
        self.root.withdraw()
        self.root.iconphoto(False, ImageTk.PhotoImage(icon))
        self.root.title(t('PDF to pictures'))
        self.root.resizable(False, False)
        self.main_frame = ttk.Frame(self.root, padding='0')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        self.create_widgets()
        self.root.update_idletasks()
        self.root.minsize(
            self.main_frame.winfo_reqwidth() + 10,
            self.main_frame.winfo_reqheight() + 10
        )
        self.root.deiconify()
        self.status_queue = None
        self.save_process = None
        center_window(self.root)
        
    def create_widgets(self):
        frame = ttk.LabelFrame(self.main_frame, text=t('Settings :'), padding='0',style='Dark.TLabelframe')
        frame.grid(row=0, column=0, sticky='ew', padx=10, pady=5)

        tk.Label(frame, text=t('File : '),font=self.font).grid(row=0, column=0, sticky='e')
        self.settings['entry_file'] = StringVar(value='')
        self.controls_list['entry_file'] = ttk.Entry(
                frame,
                textvariable=self.settings['entry_file'],
                width=50,
                font=self.font
            )
        self.controls_list['entry_file'].grid(row=0, column=1, sticky='w', padx=3, pady=2)
        self.controls_list['entry_file'].bind('<Button-3>', right_click_menu)
        tk.Button(frame, text=t('Browse'), command=self.browse_file,font=self.font).grid(row=0, column=2, padx=1, sticky='e')

        tk.Label(frame, text=t('Save Folder : '),font=self.font).grid(row=1, column=0, sticky='e')
        self.settings['entry_folder'] = StringVar(value='')
        self.controls_list['entry_folder'] = ttk.Entry(
                frame,
                textvariable=self.settings['entry_folder'],
                width=50,
                font=self.font
            )
        self.controls_list['entry_folder'].grid(row=1, column=1, sticky='w', padx=3, pady=2)
        self.controls_list['entry_folder'].bind('<Button-3>', right_click_menu)
        tk.Button(frame, text=t('Browse'), command=self.browse_folder,font=self.font).grid(row=1, column=2, padx=1, sticky='e')

        tk.Label(frame, text=t('DPI : '),font=self.font).grid(row=2, column=0, sticky='e')
        self.settings['combobox_dpi'] = StringVar(value='200')
        self.controls_list['combobox_dpi'] = ttk.Combobox(
                frame, 
                textvariable=self.settings['combobox_dpi'],
                values=['100','200','300','400'],
                width=50,
                font=self.font
            )
        self.controls_list['combobox_dpi'].grid(row=2, column=1, sticky='w', padx=3, pady=2)

        tk.Label(frame, text=t('Rotation : '),font=self.font).grid(row=3, column=0, sticky='e')
        self.settings['combobox_rotation'] = StringVar(value='0')
        self.controls_list['combobox_rotation'] = ttk.Combobox(
                frame, 
                textvariable=self.settings['combobox_rotation'],
                width=50,
                values=['0','90','180','270'],
                font=self.font
            )
        self.controls_list['combobox_rotation'].grid(row=3, column=1, sticky='w', padx=3, pady=2)

        self.settings['Checkbutton_flip_h'] = BooleanVar(value=False)
        self.controls_list['Checkbutton_flip_h'] = tk.Checkbutton(
                frame, 
                text=t('Flip horizontal.'),
                variable=self.settings['Checkbutton_flip_h'],
                font=self.font
            )
        self.controls_list['Checkbutton_flip_h'].grid(row=4, column=1, sticky='w', padx=3, pady=2)

        self.settings['Checkbutton_flip_v'] = BooleanVar(value=False)
        self.controls_list['Checkbutton_flip_v'] = tk.Checkbutton(
                frame, 
                text=t('Flip vertical.'),
                variable=self.settings['Checkbutton_flip_v'],
                font=self.font
            )
        self.controls_list['Checkbutton_flip_v'].grid(row=5, column=1, sticky='w', padx=3, pady=2)

        frame3 = ttk.Frame(self.main_frame)
        frame3.grid(row=1, column=0, sticky='e', pady=10)
        self.controls_list['save_import_button'] = tk.Button(frame3, text=t('Convert And Import to vMix'), command=self.save_import,font=self.font)
        self.controls_list['save_import_button'].grid(row=0, column=2, padx=5, sticky='e')
        self.controls_list['save_button'] = tk.Button(frame3, text='   ' + t('Convert') + '   ', command=self.save,font=self.font)
        self.controls_list['save_button'].grid(row=0, column=1, padx=5, sticky='e')

        self.controls_list['progress'] = tk.Label(frame3, text='',font=self.font)
        self.controls_list['progress'].grid(row=0, column=0, sticky='e')
        self.root.update()
        hwnd = self.root.winfo_id()
        shell32.DragAcceptFiles(hwnd, True)
        self.new_wndproc = WNDPROC_TYPE(self.on_drop_files)
        self.original_wndproc = SetWindowLongPtr(hwnd, GWL_WNDPROC, self.new_wndproc)
        
    def browse_file(self):
        filepath = filedialog.askopenfilename(
                    initialdir=self.initialdir_in,
                    title=t('Open file:'),
                    filetypes=(('PDF file', '*.pdf'),),
                    defaultextension='.pdf',
                    parent=self.root
                )
        if filepath:
            self.settings['entry_file'].set(filepath.replace('/','\\'))
            self.initialdir_in = os.path.dirname(self.settings['entry_file'].get())
            self.settings['entry_folder'].set(get_windows_path('Desktop') + '\\' + Path(self.settings['entry_file'].get()).stem)
    
    def browse_folder(self):
        folderpath = filedialog.askdirectory(
                    initialdir=self.initialdir_out,
                    title=t('Save folder:'),
                    parent=self.root
                )
        if folderpath:
            self.settings['entry_folder'].set(folderpath.replace('/','\\'))
            self.initialdir_out = os.path.dirname(self.settings['entry_folder'].get())
            
    def save_import(self):
        self.save(True)

    def save(self,import_vmix=False):
        if not os.path.exists(self.settings['entry_file'].get()):
            self.controls_list['progress'].config(text=t('Please select file input.'))
            return
        self.controls_list['save_button']['state']= tk.DISABLED
        self.controls_list['save_import_button']['state']= tk.DISABLED
        self.status_queue = multiprocessing.Queue()
        self.save_process = multiprocessing.Process(target=save_pdf, args=(
            import_vmix,
            self.settings['entry_file'].get(),
            self.settings['entry_folder'].get(),
            self.settings['combobox_dpi'].get(),
            self.settings['combobox_rotation'].get(),
            self.settings['Checkbutton_flip_h'].get(),
            self.settings['Checkbutton_flip_v'].get(),
            self.status_queue
        ))
        
        self.save_process.start()
        self.controls_list['progress'].config(text='0%')
        self.check_queue()
        
    def check_queue(self):
        try:
            update = self.status_queue.get(block=False)
            if update == "DONE" or update.startswith("Error:"):
                self.controls_list['progress'].config(text=t(update))
                self.controls_list['save_button'].config(state="normal")
                self.controls_list['save_import_button'].config(state="normal")
                self.root.update_idletasks()
                self.save_process.join()
                return
            else:
                self.controls_list['progress'].config(text=update)
                self.root.update_idletasks()
        except multiprocessing.queues.Empty:
            if self.save_process is not None and not self.save_process.is_alive() and self.status_queue.empty():
                self.controls_list['progress'].config(text=t('Failed'))
                self.controls_list['save_button'].config(state="normal")
                self.controls_list['save_import_button'].config(state="normal")
                return
        self.root.after(100, self.check_queue)
        
class ffmpeg_window:
    ffmpeg_default_settings = {
        'ffmpeg_settings_profile':{
            'selection':t('NEW_PROFILE (DEFAULT_SETTINGS)'),
            'profiles':{
                t('NEW_PROFILE (KEEP_PREVIOUS_SETTINGS)'):{},
                t('NEW_PROFILE (DEFAULT_SETTINGS)'):{
                    'ffmpeg_destination_preset':t('Save to file'),
                    'ffmpeg_destination':get_windows_path('Desktop') + '\\%Y-%m-%d_%H-%M-%S.mp4',
                    'ffmpeg_vmix_video_device':'vMix Video',
                    'ffmpeg_vmix_audio_device':'vMix Audio',
                    'ffmpeg_encoder':f'hevc_qsv ({t("Intel GPU, Not all GPU supports")})',
                    'ffmpeg_preset':'veryfast',
                    'ffmpeg_profile':'main',
                    'ffmpeg_dimension':'1920x1080',
                    'ffmpeg_video_bitrate':'3000',
                    'ffmpeg_threads':t('All Available'),
                    'ffmpeg_output_frame_rate':'30',
                    'ffmpeg_audio_codec':'aac -profile:a aac_low -aac_coder twoloop -async 15',
                    'ffmpeg_audio_bitrate':'128',
                    'ffmpeg_input_buffer':'-rtbufsize 128M',
                    'ffmpeg_fifo_queue_size':'240',
                    'ffmpeg_output_flush_packets':True,
                    'ffmpeg_show_window':True,
                    'ffmpeg_enable_experiment':False,
                    'ffmpeg_enable_sound':True,
                    'ffmpeg_template_one':'ffmpeg.exe -y {ffmpeg_input_buffer} -err_detect ignore_err {ffmpeg_hwaccel} -f dshow -i "video={ffmpeg_vmix_video_device}:audio={ffmpeg_vmix_audio_device}" -codec:v {ffmpeg_encoder} -pix_fmt yuv420p -s:v {ffmpeg_dimension} -r {ffmpeg_output_frame_rate} -g {ffmpeg_output_frame_rate} -threads {ffmpeg_threads} -bufsize:v {ffmpeg_video_maxbitrate} -profile:v {ffmpeg_profile} -bf 0 -preset:v {ffmpeg_preset} -tune zerolatency -b:v {ffmpeg_video_bitrate} -maxrate:v {ffmpeg_video_maxbitrate} -low_power 1 -async_depth 1 {ffmpeg_enable_sound} -codec:a {ffmpeg_audio_codec} -b:a {ffmpeg_audio_bitrate} -ar 48000 -ac 2 -bufsize:a 1024k -fps_mode cfr {experimental} -flush_packets {ffmpeg_output_flush_packets} -f fifo -fifo_format {ffmpeg_destination_a} -attempt_recovery 1 -drop_pkts_on_overflow 1 -max_recovery_attempts 10 -queue_size {ffmpeg_fifo_queue_size} -map 0:v -map 0:a "{ffmpeg_destination_b}"',
                    'ffmpeg_template_multiple':'ffmpeg.exe -y {ffmpeg_input_buffer} -err_detect ignore_err {ffmpeg_hwaccel} -f dshow -i "video={ffmpeg_vmix_video_device}:audio={ffmpeg_vmix_audio_device}" -codec:v {ffmpeg_encoder} -pix_fmt yuv420p -s:v {ffmpeg_dimension} -r {ffmpeg_output_frame_rate} -g {ffmpeg_output_frame_rate} -threads {ffmpeg_threads} -bufsize:v {ffmpeg_video_maxbitrate} -profile:v {ffmpeg_profile} -bf 0 -preset:v {ffmpeg_preset} -tune zerolatency -b:v {ffmpeg_video_bitrate} -maxrate:v {ffmpeg_video_maxbitrate} -low_power 1 -async_depth 1 {ffmpeg_enable_sound} -codec:a {ffmpeg_audio_codec} -b:a {ffmpeg_audio_bitrate} -ar 48000 -ac 2 -bufsize:a 1024k -fps_mode cfr {experimental} -flush_packets {ffmpeg_output_flush_packets} -f tee -use_fifo 1 -fifo_options "attempt_recovery=1:drop_pkts_on_overflow=1:max_recovery_attempts=10:queue_size={ffmpeg_fifo_queue_size}" -map 0:v -map 0:a "{loop_destinations}"'
                },
                f'{t("NEW_PROFILE (DEFAULT_SETTINGS)")}({t("HLS Template 3 Resolutions")})':{
                    'ffmpeg_destination_preset':t('Save to file (Open file browser)'),
                    'ffmpeg_destination':get_windows_path('Desktop') + '\\master.m3u8',
                    'ffmpeg_vmix_video_device':'vMix Video',
                    'ffmpeg_vmix_audio_device':'vMix Audio',
                    'ffmpeg_encoder':f'hevc_qsv ({t("Intel GPU, Not all GPU supports")})',
                    'ffmpeg_preset':'veryfast',
                    'ffmpeg_profile':'main',
                    'ffmpeg_dimension':'1920x1080',
                    'ffmpeg_video_bitrate':'3000',
                    'ffmpeg_threads':t('All Available'),
                    'ffmpeg_output_frame_rate':'30',
                    'ffmpeg_audio_codec':'aac -profile:a aac_low -aac_coder twoloop -async 15',
                    'ffmpeg_audio_bitrate':'128',
                    'ffmpeg_input_buffer':'-rtbufsize 128M',
                    'ffmpeg_fifo_queue_size':'240',
                    'ffmpeg_output_flush_packets':True,
                    'ffmpeg_show_window':True,
                    'ffmpeg_enable_experiment':False,
                    'ffmpeg_enable_sound':True,
                    'ffmpeg_template_one':'ffmpeg.exe -y {ffmpeg_input_buffer} -err_detect ignore_err {ffmpeg_hwaccel} -f dshow -i "video={ffmpeg_vmix_video_device}:audio={ffmpeg_vmix_audio_device}" -map 0:v:0 -map 0:a:0 -map 0:v:0 -map 0:a:0 -map 0:v:0 -map 0:a:0 -c:v {ffmpeg_encoder} -pix_fmt yuv420p -r {ffmpeg_output_frame_rate} -g {ffmpeg_output_frame_rate} -profile:v {ffmpeg_profile} -bf 0 -tune zerolatency -low_power 1 -async_depth 1 {ffmpeg_enable_sound} -codec:a {ffmpeg_audio_codec} -b:a {ffmpeg_audio_bitrate} -ar 48000 -bufsize:a 1024k -fps_mode cfr -flush_packets {ffmpeg_output_flush_packets} -preset {ffmpeg_preset} -threads {ffmpeg_threads} -filter:v:0 scale={ffmpeg_dimension_0} -maxrate:v:0 {ffmpeg_video_maxbitrate_0} -b:v:0 {ffmpeg_video_bitrate_0} -filter:v:1 scale={ffmpeg_dimension_1} -maxrate:v:1 {ffmpeg_video_maxbitrate_1} -b:v:1 {ffmpeg_video_bitrate_1} -filter:v:2 scale={ffmpeg_dimension_2} -maxrate:v:2 {ffmpeg_video_maxbitrate_2} -b:v:2 {ffmpeg_video_bitrate_2} -var_stream_map "v:0,a:0,name:{ffmpeg_dimension_h_0}p v:1,a:1,name:{ffmpeg_dimension_h_1}p v:2,a:2,name:{ffmpeg_dimension_h_2}p" -f hls -hls_time 1 -hls_list_size 3 -hls_delete_threshold 1 -hls_flags split_by_time+independent_segments+delete_segments -master_pl_name "{ffmpeg_destination_c}" -y "{ffmpeg_destination_c_folder}{ffmpeg_destination_d}"',
                    'ffmpeg_template_multiple':'ffmpeg.exe -y {ffmpeg_input_buffer} -err_detect ignore_err {ffmpeg_hwaccel} -f dshow -i "video={ffmpeg_vmix_video_device}:audio={ffmpeg_vmix_audio_device}" -map 0:v:0 -map 0:a:0 -map 0:v:0 -map 0:a:0 -map 0:v:0 -map 0:a:0 -c:v {ffmpeg_encoder} -pix_fmt yuv420p -r {ffmpeg_output_frame_rate} -g {ffmpeg_output_frame_rate} -profile:v {ffmpeg_profile} -bf 0 -tune zerolatency -low_power 1 -async_depth 1 {ffmpeg_enable_sound} -codec:a {ffmpeg_audio_codec} -b:a {ffmpeg_audio_bitrate} -ar 48000 -bufsize:a 1024k -fps_mode cfr -flush_packets {ffmpeg_output_flush_packets} -preset {ffmpeg_preset} -threads {ffmpeg_threads} -filter:v:0 scale={ffmpeg_dimension_0} -maxrate:v:0 {ffmpeg_video_maxbitrate_0} -b:v:0 {ffmpeg_video_bitrate_0} -filter:v:1 scale={ffmpeg_dimension_1} -maxrate:v:1 {ffmpeg_video_maxbitrate_1} -b:v:1 {ffmpeg_video_bitrate_1} -filter:v:2 scale={ffmpeg_dimension_2} -maxrate:v:2 {ffmpeg_video_maxbitrate_2} -b:v:2 {ffmpeg_video_bitrate_2} -var_stream_map "v:0,a:0,name:{ffmpeg_dimension_h_0}p v:1,a:1,name:{ffmpeg_dimension_h_1}p v:2,a:2,name:{ffmpeg_dimension_h_2}p" -f hls -hls_time 1 -hls_list_size 3 -hls_delete_threshold 1 -hls_flags split_by_time+independent_segments+delete_segments -master_pl_name "{ffmpeg_destination_c}" -y "{ffmpeg_destination_c_folder}{ffmpeg_destination_d}"'
                },
                f'{t("NEW_PROFILE (DEFAULT_SETTINGS)")}({t("Gstreamer send stream webrtc h264")})':{
                    'ffmpeg_destination_preset':t('Send to webrtc server (Gstreamer)'),
                    'ffmpeg_destination':'"ws://SIGNALLER_IP:SIGNALLER_PORT" meta="meta,name=STREAM_ID"',
                    'ffmpeg_vmix_video_device':'vMix Video',
                    'ffmpeg_vmix_audio_device':'CABLE Output (VB-Audio Virtual Cable)',
                    'ffmpeg_encoder':f'hevc_qsv ({t("Intel GPU, Not all GPU supports")})',
                    'ffmpeg_preset':'veryfast',
                    'ffmpeg_profile':'main',
                    'ffmpeg_dimension':'1920x1080',
                    'ffmpeg_video_bitrate':'3000',
                    'ffmpeg_threads':t('All Available'),
                    'ffmpeg_output_frame_rate':'30',
                    'ffmpeg_audio_codec':'aac -profile:a aac_low -aac_coder twoloop -async 15',
                    'ffmpeg_audio_bitrate':'128',
                    'ffmpeg_input_buffer':'-rtbufsize 128M',
                    'ffmpeg_fifo_queue_size':'240',
                    'ffmpeg_output_flush_packets':True,
                    'ffmpeg_show_window':True,
                    'ffmpeg_enable_experiment':False,
                    'ffmpeg_enable_sound':True,
                    'ffmpeg_template_one':'gst-launch-1.0 webrtcsink name=ws signaller::uri={ffmpeg_destination_b} mfvideosrc device-name="{ffmpeg_vmix_video_device}" ! video/x-raw, format=UYVY ! videoconvert ! queue ! videoscale ! "video/x-raw,width={gstreamer_width},height={gstreamer_height}" ! videorate ! "video/x-raw,framerate={gstreamer_framerate}" ! openh264enc bitrate={gstreamer_video_bitrate} ! h264parse ! ws. {gstreamer_audio_device} ! queue ! audioconvert ! audioresample ! opusenc bitrate={gstreamer_audio_bitrate} perfect-timestamp=true ! ws.',
                    'ffmpeg_template_multiple':'gst-launch-1.0 webrtcsink name=ws signaller::uri={ffmpeg_destination_b} mfvideosrc device-name="{ffmpeg_vmix_video_device}" ! video/x-raw, format=UYVY ! videoconvert ! queue ! videoscale ! "video/x-raw,width={gstreamer_width},height={gstreamer_height}" ! videorate ! "video/x-raw,framerate={gstreamer_framerate}" ! openh264enc bitrate={gstreamer_video_bitrate} ! h264parse ! ws. {gstreamer_audio_device} ! queue ! audioconvert ! audioresample ! opusenc bitrate={gstreamer_audio_bitrate} perfect-timestamp=true ! ws.'
                },
                f'{t("NEW_PROFILE (DEFAULT_SETTINGS)")}({t("Gstreamer receive webrtc h264 stream to srt listen mode on http://127.0.0.1:1234)")}':{
                    'ffmpeg_destination_preset':t('Gstreamer webrtc server (Gstreamer) signaller and info'),
                    'ffmpeg_destination':'"ws://SIGNALLER_IP:SIGNALLER_PORT" meta="meta,name=STREAM_ID"',
                    'ffmpeg_vmix_video_device':'vMix Video',
                    'ffmpeg_vmix_audio_device':'CABLE Output (VB-Audio Virtual Cable)',
                    'ffmpeg_encoder':f'hevc_qsv ({t("Intel GPU, Not all GPU supports")})',
                    'ffmpeg_preset':'veryfast',
                    'ffmpeg_profile':'main',
                    'ffmpeg_dimension':'1920x1080',
                    'ffmpeg_video_bitrate':'3000',
                    'ffmpeg_threads':t('All Available'),
                    'ffmpeg_output_frame_rate':'30',
                    'ffmpeg_audio_codec':'aac -profile:a aac_low -aac_coder twoloop -async 15',
                    'ffmpeg_audio_bitrate':'128',
                    'ffmpeg_input_buffer':'-rtbufsize 128M',
                    'ffmpeg_fifo_queue_size':'240',
                    'ffmpeg_output_flush_packets':True,
                    'ffmpeg_show_window':True,
                    'ffmpeg_enable_experiment':False,
                    'ffmpeg_enable_sound':True,
                    'ffmpeg_template_one':'gst-launch-1.0 mpegtsmux name=flvmux ! srtserversink uri=srt://:1234 webrtcsrc name=whep connect-to-first-producer=true signaller::uri={ffmpeg_destination_b} ! rtpopusdepay ! queue ! flvmux. whep. ! rtph264depay ! h264parse ! queue ! flvmux.',
                    'ffmpeg_template_multiple':'gst-launch-1.0 mpegtsmux name=flvmux ! srtserversink uri=srt://:1234 webrtcsrc name=whep connect-to-first-producer=true signaller::uri={ffmpeg_destination_b} ! rtpopusdepay ! queue ! flvmux. whep. ! rtph264depay ! h264parse ! queue ! flvmux.'
                }
            }
        },
        'ffmpeg_destination_preset':{
                '':[],
                t('Send to rtsp tcp server'):['','rtsp_tcp://MEDIASERVER_IP:MEDIASERVER_PORT/mystream'],
                t('Send to rtsp udp server'):['','rtsp_udp://MEDIASERVER_IP:MEDIASERVER_PORT/mystream'],
                t('Save to file (Open file browser)'):[''],
                t('Save to file'):['',get_windows_path('Desktop') + '\\%Y-%m-%d_%H-%M-%S.mp4'],
                t('ffmpeg as a SRT server (accept one client)'):['','srt://0.0.0.0:1234?mode=listener&latency=100&congestion=live'],
                t('ffmpeg as a SRT server (accept one client) and save to file (Multiple destinations)'):['','[srt://0.0.0.0:1234?mode=listener&latency=100&transtype=live&congestion=live][' + get_windows_path('Desktop') + '\\%Y-%m-%d_%H-%M-%S.mp4]'],
                t('Send to youtube live'):['','rtmp://a.rtmp.youtube.com/live2/YOUR_STREAM_KEY_HERE'],
                t('Send to YouTube Live and save to file (Multiple destinations)'):['','[rtmp://a.rtmp.youtube.com/live2/YOUR_STREAM_KEY_HERE][' + get_windows_path('Desktop') + '\\%Y-%m-%d_%H-%M-%S.mp4]'],
                t('Gstreamer webrtc server (Gstreamer) signaller and info'):['','"ws://SIGNALLER_IP:SIGNALLER_PORT" meta="meta,name=STREAM_ID"'],
        },
        'ffmpeg_vmix_video_device':['','vMix Video','vMix Video External 2','vMix Video External 3','vMix Video External 4'],
        'ffmpeg_vmix_audio_device':['','vMix Audio','vMix Audio - 16Ch','vMix Audio - Bus A','vMix Audio - Bus B','vMix Audio - Bus C','vMix Audio - Bus D','vMix Audio - Bus E','vMix Audio - Bus F','vMix Audio - Bus G','vMix Audio - M A','vMix Audio - M A B','vMix Audio - M A B C 8Ch','vMix Audio - F G','CABLE Output (VB-Audio Virtual Cable)', 'Gstreamer system sound output', 'Gstreamer system sound input'],
        'ffmpeg_fifo_queue_size':['','60','120','240','480','600'],
        'ffmpeg_encoder':[
            '',f'libx264 ({t("CPU")})',f'libx265 ({t("CPU")})',f'h264_qsv ({t("Intel GPU, Not all GPU supports")})',f'hevc_qsv ({t("Intel GPU, Not all GPU supports")})',
                        f'av1_qsv ({t("Intel GPU, Not all GPU supports")})',f'h264_nvenc ({t("Nvidia GPU, Not all GPU supports")})',f'hevc_nvenc ({t("Nvidia GPU, Not all GPU supports")})',
                        f'av1_nvenc ({t("Nvidia GPU, Not all GPU supports")})',f'h264_amf ({t("AMD GPU, Not all GPU supports")})',f'hevc_amf ({t("AMD GPU, Not all GPU supports")})',f'av1_amf ({t("AMD GPU, Not all GPU supports")})',
                        f'libvvenc ({t("CPU")})'
        ],
        'ffmpeg_preset':['','ultrafast','veryfast','fast'],
        'ffmpeg_profile':['','baseline','main','main10'],
        'ffmpeg_dimension':['','854x480','1280x720','1920x1080','2560x1440','3840x2160'],
        'ffmpeg_video_bitrate':['','500','750','1000','1500','2000','3000','4000','6000','8000','16000','32000'],
        'ffmpeg_threads':['','1','2','3','4','5','6','7','8',t('All Available')],
        'ffmpeg_output_frame_rate':['','25','29.97','30','60'],
        'ffmpeg_audio_codec':['','aac -profile:a aac_low -aac_coder twoloop -async 15','libopus -frame_duration 80 -application lowdelay -compression_level 3 -async 15'],
        'ffmpeg_audio_bitrate':['','64','96','128','256'],
        'ffmpeg_input_buffer':['','-fflags +flush_packets+nobuffer','-rtbufsize 128M','-rtbufsize 256M']
    }
    
    def on_close(self):
        global ffmpeg_window_is_up
        ffmpeg_window_is_up = False
        self.root.unbind_all('<MouseWheel>')
        self.root.destroy()
            
    def __init__(self, root):
        global ffmpeg_window_is_up
        try:
            with open(os.path.expanduser('~\\vmix-helper.conf'), 'rb') as f:
                ffmpeg_settings = pickle.load(f)
        except:
            ffmpeg_settings = copy.deepcopy(self.ffmpeg_default_settings)
        self.settings = {}

        self.ffmpeg_settings = ffmpeg_settings
        self.controls_list = {}
        self.font = (font_family,font_size,font_weight)
        self.initialdir_out=os.path.expanduser('~')
        self.root = tk.Toplevel(root)
        self.root.withdraw()
        self.root.protocol('WM_DELETE_WINDOW', self.on_close)
        self.root.iconphoto(False, ImageTk.PhotoImage(icon))
        self.root.title('FFmpeg/Gstreamer (Test)')

        self.main_main_frame = ttk.Frame(self.root, padding='0')
        self.main_main_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(self.main_main_frame, highlightthickness=0, bd=0)
        self.my_scrollbar = ttk.Scrollbar(self.main_main_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.my_scrollbar.set)
        self.canvas.bind_all('<MouseWheel>', self.on_mousewheel)
        self.main_frame = ttk.Frame(self.canvas)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame_window = self.canvas.create_window((0,0), window=self.main_frame, anchor="nw")
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        self.main_frame.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        
        self.create_widgets()

        self.my_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.root.update_idletasks()

        screen_height = self.root.winfo_screenheight()
        
        desired_width = self.main_frame.winfo_reqwidth() + 40
        
        safe_max_height = int(screen_height * 0.8) 
        
        desired_height = min(self.main_frame.winfo_reqheight() + 80, safe_max_height)
        
        self.root.geometry(f"{desired_width}x{desired_height}")
        self.root.minsize(desired_width, 400)

        self.process_command()
        ffmpeg_window_is_up = True
        self.root.deiconify()
        center_window(self.root)

    def on_canvas_configure(self, event):
        self.canvas.itemconfigure(self.main_frame_window, width=event.width)
        
    def create_widgets(self):
        global ffmpeg_processes
        tk.Label(self.main_frame, text=t('External Output\'s must be enabled from settings window, Then click "External" button on vMix\'s main window at the bottom.'), font=(font_family,10,'bold'), fg="red", bg="yellow").grid(row=0, column=0, sticky='w')
        frame = ttk.LabelFrame(self.main_frame, text=t('Profiles:'), padding='0')
        frame.grid(row=1, column=0, sticky='ew', padx=10, pady=5)
        frame.columnconfigure(1, weight=1)
        frame.bind('<Button-1>', self.on_value_change)
        ttk.Label(frame, text=t('Profile: '),font=(self.font[0], 12, 'bold')).grid(row=0, column=0, sticky='e')
        self.settings['ffmpeg_settings_profile'] = StringVar(value=self.ffmpeg_settings['ffmpeg_settings_profile']['selection'])
        self.controls_list['ffmpeg_settings_profile_combobox'] = ttk.Combobox(
            frame, 
            textvariable=self.settings['ffmpeg_settings_profile'],
            values=list(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'].keys()), 
            width=75,
            font=(self.font[0], 12, 'bold')
        )
        self.controls_list['ffmpeg_settings_profile_combobox'].grid(row=0, column=1, sticky='ew', padx=3, pady=2)
        self.controls_list['ffmpeg_settings_profile_combobox'].bind('<<ComboboxSelected>>', self.on_settings_profile_change)
        self.controls_list['ffmpeg_settings_profile_combobox'].bind('<Button-3>', right_click_menu)
        self.controls_list['ffmpeg_settings_profile_combobox'].bind("<MouseWheel>", self.redirect_scroll)
        
        self.controls_list['ffmpeg_number_processes'] = ttk.Label(frame, text=f'{t("Number of running processes")} : {str(len(ffmpeg_processes))}',font=(self.font[0], 12, 'bold'))
        self.controls_list['ffmpeg_number_processes'].grid(row=0, column=2, sticky='w')
        
        frame = ttk.LabelFrame(self.main_frame, text=t('Profile settings :'), padding='0')
        frame.grid(row=2, column=0, sticky='ew', padx=10, pady=5)
        frame.columnconfigure(1, weight=1)
        frame.bind('<Button-1>', self.on_value_change)
        
        labels = [t('Destination preset: '),t('Destination: '),t('Input video device: '),t('Input audio device: '),t('Video encoder: '),t('Encoder preset: '),t('Encoder profile: '),
        t('Output video dimension: '),t('Output video bitrate (kbps): '),t('Numbers of threads: '),t('Output video frame rate (fps): '),t('Output audio encoder and settings: '),
        t('Output audio bitrate (kbps): '),t('Input buffer settings: '),t('Output buffer size (packets): '),t('Enable output buffer flush immediately.'),t('Show console window.'),
        t('Enable experimental (Required for AV1 encoding for stream).'),t('Enable output audio.')]
        ind = 0
        profile_selecetd = self.ffmpeg_settings['ffmpeg_settings_profile']['selection']
        for key, value in self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd].items():
            if key == 'ffmpeg_template_one':break
            if isinstance(value, bool):
                self.settings[key] = BooleanVar(value=self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd][key])
                self.controls_list[f'{key}_checkbutton'] = tk.Checkbutton(frame, text=labels[ind], variable=self.settings[key], command=self.on_value_change, font=self.font)
                self.controls_list[f'{key}_checkbutton'].grid(row=ind+1, column=0, columnspan=3, sticky='w', padx=3, pady=1)
                ind+=1
                continue
            ttk.Label(frame, text=labels[ind],font=self.font).grid(row=ind+1, column=0, sticky='e')
            self.settings[key] = StringVar(value=self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd][key])
            self.controls_list[f'{key}_combobox'] = ttk.Combobox(
                frame, 
                textvariable=self.settings[key],
                values=(list(self.ffmpeg_settings['ffmpeg_destination_preset'].keys()) if key == 'ffmpeg_destination_preset' else (self.ffmpeg_settings['ffmpeg_destination_preset'][self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_destination_preset']] if key == 'ffmpeg_destination' else self.ffmpeg_settings[key])),
                width=(110 if 'destination' in key else 40),
                font=self.font
            )
            self.controls_list[f'{key}_combobox'].grid(row=ind+1, column=1, sticky=('ew' if 'destination' in key else 'w'), padx=3, pady=2)
            self.controls_list[f'{key}_combobox'].bind('<<ComboboxSelected>>', self.on_value_change if key != 'ffmpeg_destination_preset' else self.on_destination_preset_change)
            self.controls_list[f'{key}_combobox'].bind('<FocusOut>', self.on_value_change if key != 'ffmpeg_destination_preset' else self.on_destination_preset_change)
            self.controls_list[f'{key}_combobox'].bind('<Button-3>', right_click_menu)
            self.controls_list[f'{key}_combobox'].bind("<MouseWheel>", self.redirect_scroll)
            ind+=1
            
        frame2 = ttk.LabelFrame(self.main_frame, text=t('Command :'), padding='10')
        frame2.grid(row=3, column=0, sticky='ew', padx=5, pady=5)
        self.tab_control = ttk.Notebook(frame2)
        labels3 = [t('The command'),t('Command template for one destination'),t('Command template for multiple destinations')]
        for i in range(3):
            self.controls_list[f'tab{i}'] = ttk.Frame(self.tab_control)
            self.controls_list[f'tab{i}_textbox'] = tk.Text(self.controls_list[f'tab{i}'], font=(self.font[0], 12, 'bold' if i ==0 else 'normal'), height=6, width=100, wrap=tk.WORD)
            self.controls_list[f'tab{i}_textbox'].grid(row=0, column=0, sticky='nsew', padx=3, pady=2)

            self.controls_list[f'tab{i}_scroll'] = ttk.Scrollbar(self.controls_list[f'tab{i}'], orient='vertical', command=self.controls_list[f'tab{i}_textbox'].yview)
            self.controls_list[f'tab{i}_textbox'].configure(yscrollcommand=self.controls_list[f'tab{i}_scroll'].set)
            self.controls_list[f'tab{i}_scroll'].grid(row=0, column=1, sticky='ns')
            self.controls_list[f'tab{i}'].grid_rowconfigure(0, weight=1)
            self.controls_list[f'tab{i}'].grid_columnconfigure(0, weight=1)
            self.controls_list[f'tab{i}'].grid_columnconfigure(1, weight=0)
            self.controls_list[f'tab{i}_textbox'].insert('1.0', '' if i == 0 else (self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_template_one'] if i==1 else self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_template_multiple']))
            self.controls_list[f'tab{i}_textbox'].bind('<Button-3>', right_click_menu)
            self.tab_control.add(self.controls_list[f'tab{i}'], text=labels3[i])
        self.tab_control.pack(expand=True, fill='both')
        
        frame3 = ttk.Frame(self.main_main_frame, padding="10")
        frame3.pack(side=tk.BOTTOM, fill=tk.X, expand=False) 
        
        tk.Button(frame3, text=f'    {t("Start")}    ', command=self.start_ffmpeg, font=self.font).grid(row=0, column=0, padx=5, sticky='w')
        tk.Button(frame3, text=t('Remove This Profile'), command=self.remove_profile, font=self.font).grid(row=0, column=5, padx=5, sticky='w')
        tk.Button(frame3, text=t('Restore default'), command=self.restore_default, font=self.font).grid(row=0, column=4, padx=5, sticky='w')
        tk.Button(frame3, text=t('Get address'), command=self.get_ffmpeg_url, font=self.font).grid(row=0, column=3, padx=5, sticky='w')
        tk.Button(frame3, text=t('Close all processes'), command=self.close_ffmpeg, font=self.font).grid(row=0, column=2, padx=5, sticky='w')
        tk.Button(frame3, text=t('Save Settings'), command=self.save_settings, font=self.font).grid(row=0, column=1, padx=5, sticky='w')
    
    def is_combobox_popdown_open(self):
        for widget in self.controls_list.values():
            if not isinstance(widget, ttk.Combobox):
                continue
            popdown = f'{widget}.popdown'
            try:
                if int(self.root.tk.call('winfo', 'exists', popdown)) and int(self.root.tk.call('winfo', 'ismapped', popdown)):
                    return True
            except tk.TclError:
                continue
        return False

    def on_mousewheel(self, event):
        if self.is_combobox_popdown_open():
            return
        try:
            if str(self.root.tk.call('winfo', 'toplevel', str(event.widget))) != str(self.root):
                return
        except tk.TclError:
            return
        if event.delta:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), 'units')
            
    def redirect_scroll(self, event):
        self.on_mousewheel(event)
        return 'break'
        
    def save_settings(self, ignore_name=False):
        if not ignore_name:
            profile_name = self.settings['ffmpeg_settings_profile'].get()
            if (profile_name == '') or (profile_name in list(self.ffmpeg_default_settings['ffmpeg_settings_profile']['profiles'].keys())):
                CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Change settings profile name.'))
                return
            if self.settings['ffmpeg_destination_preset'].get() == '':
                CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Set a name for destination preset.'))
                return
        selected_profile = ''
        selected_destination_profile = ''
        for key, value in self.settings.items():
            val = value.get()
            if key=='ffmpeg_settings_profile':
                selected_profile = val
                self.ffmpeg_settings['ffmpeg_settings_profile']['selection'] = val
                if val not in list(self.ffmpeg_settings[key]['profiles'].keys()):
                    self.ffmpeg_settings[key]['profiles'].update({val:{}})
                    self.controls_list['ffmpeg_settings_profile_combobox']['values'] = list(self.ffmpeg_settings[key]['profiles'].keys())
                continue
            elif key=='ffmpeg_destination_preset':
                selected_destination_profile = val;
                if val not in list(self.ffmpeg_settings[key].keys()):
                    self.ffmpeg_settings[key].update({val:['']})
                    self.controls_list['ffmpeg_destination_preset_combobox']['values'] = list(self.ffmpeg_settings[key].keys())
            elif key == 'ffmpeg_destination':
                if self.settings['ffmpeg_destination_preset'].get() != t('Save to file (Open file browser)'):
                    if val not in self.ffmpeg_settings['ffmpeg_destination_preset'][selected_destination_profile]:
                        self.ffmpeg_settings['ffmpeg_destination_preset'][selected_destination_profile].append(val)
                        self.controls_list['ffmpeg_destination_combobox']['values'] = self.ffmpeg_settings['ffmpeg_destination_preset'][selected_destination_profile]
            elif isinstance(val, bool) == False and val not in self.ffmpeg_settings[key]:
                self.ffmpeg_settings[key].append(val)
                self.controls_list[f'{key}_combobox']['values'] = self.ffmpeg_settings[key]
            self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][selected_profile][key]=val
        self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][selected_profile]['ffmpeg_template_one'] = self.controls_list[f'tab1_textbox'].get('1.0', tk.END).strip()
        self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][selected_profile]['ffmpeg_template_multiple'] = self.controls_list[f'tab2_textbox'].get('1.0', tk.END).strip()
        settings_path = os.path.expanduser('~\\vmix-helper.conf')
        try:
            with open(settings_path, 'wb') as f:
                pickle.dump(self.ffmpeg_settings, f)
        except Exception as e:
            CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=e)
            return
        self.process_command()
        CustomMessageBox(main_root, msg_type='info', title=t('Success'),message=f'{t("Settings saved successful in")} {settings_path}')
        
    def restore_default(self):
        self.ffmpeg_settings = copy.deepcopy(self.ffmpeg_default_settings)
        profile_selecetd = self.ffmpeg_settings['ffmpeg_settings_profile']['selection']
        for key, value in self.settings.items():
            if key == 'ffmpeg_settings_profile':
                self.settings['ffmpeg_settings_profile'].set(profile_selecetd)
                self.controls_list[f'ffmpeg_settings_profile_combobox']['values'] = list(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'].keys())
                continue
            self.settings[key].set(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd][key])
            if not isinstance(value.get(), bool):
                self.controls_list[f'{key}_combobox']['values'] = list(self.ffmpeg_settings['ffmpeg_destination_preset'].keys()) if key == 'ffmpeg_destination_preset' else (self.ffmpeg_settings['ffmpeg_destination_preset'][self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_destination_preset']] if key == 'ffmpeg_destination' else self.ffmpeg_settings[key])

        self.controls_list['tab1_textbox'].delete('1.0', tk.END)
        self.controls_list['tab2_textbox'].delete('1.0', tk.END)
        self.controls_list['tab1_textbox'].insert('1.0', self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_template_one'])
        self.controls_list['tab2_textbox'].insert('1.0', self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]['ffmpeg_template_multiple'])
        self.process_command()
        self.save_settings(ignore_name=True)
        
    def on_settings_profile_change(self,event):
        profile_selecetd = self.settings['ffmpeg_settings_profile'].get()
        if (profile_selecetd == t('NEW_PROFILE (KEEP_PREVIOUS_SETTINGS)')) or (profile_selecetd not in list(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'].keys())):
            return
        selected_profile_settings = self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_selecetd]
        for key, value in self.settings.items():
            if key == 'ffmpeg_settings_profile':
                continue
            if key in selected_profile_settings:
                self.settings[key].set(selected_profile_settings[key])
        for i in range(1,3):
            self.controls_list[f'tab{i}_textbox'].delete('1.0', tk.END)
            self.controls_list[f'tab{i}_textbox'].insert('1.0', selected_profile_settings.get('ffmpeg_template_one' if i==1 else 'ffmpeg_template_multiple', ''))
        if event is not None and event.type == '35':
            if profile_selecetd in list(self.ffmpeg_default_settings['ffmpeg_settings_profile']['profiles'].keys()):
                self.on_destination_preset_change(event,defaultextension='.m3u8',filetypes=(('HLS file', '*.m3u8'), ('MP4 file', '*.mp4'), ('MKV file', '*.mkv'), ('TS file', '*.ts')))
            else:
                self.on_destination_preset_change(None,defaultextension='.m3u8',filetypes=(('HLS file', '*.m3u8'), ('MP4 file', '*.mp4'), ('MKV file', '*.mkv'), ('TS file', '*.ts')))
        self.process_command()
        
    def remove_profile(self):
        profile_name = self.settings['ffmpeg_settings_profile'].get()
        if (profile_name == '') or (profile_name in list(self.ffmpeg_default_settings['ffmpeg_settings_profile']['profiles'].keys())):
            CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Failed to delete this profile'))
            return
        if (profile_name in list(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'].keys())):
            del self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'][profile_name]
            self.settings['ffmpeg_settings_profile'].set(t('NEW_PROFILE (DEFAULT_SETTINGS)'))
            self.controls_list['ffmpeg_settings_profile_combobox']['values'] = list(self.ffmpeg_settings['ffmpeg_settings_profile']['profiles'].keys())
            self.on_settings_profile_change(None)
            self.settings['ffmpeg_settings_profile'].set(t('NEW_PROFILE (DEFAULT_SETTINGS)'))
            self.process_command()
            self.save_settings(ignore_name=True)
        
    def on_destination_preset_change(self, event, defaultextension='.mp4',filetypes=(('MP4 file', '*.mp4'), ('HLS file', '*.m3u8'), ('MKV file', '*.mkv'), ('TS file', '*.ts'))):
        if event is not None and event.type == '35':
            if (self.settings['ffmpeg_destination_preset'].get() != '') and (self.settings['ffmpeg_destination_preset'].get() in list(self.ffmpeg_settings['ffmpeg_destination_preset'].keys())):
                self.controls_list['ffmpeg_destination_combobox']['values'] = self.ffmpeg_settings['ffmpeg_destination_preset'][self.settings['ffmpeg_destination_preset'].get()]
                if(self.settings['ffmpeg_destination_preset'].get() != t('Save to file (Open file browser)')):
                    try:
                        self.settings['ffmpeg_destination'].set(self.ffmpeg_settings['ffmpeg_destination_preset'][self.settings['ffmpeg_destination_preset'].get()][1])
                    except:
                        self.settings['ffmpeg_destination'].set(self.ffmpeg_settings['ffmpeg_destination_preset'][self.settings['ffmpeg_destination_preset'].get()][0])
            else:
                self.controls_list['ffmpeg_destination_combobox']['values'] = list(OrderedDict.fromkeys([item for sublist in self.ffmpeg_settings['ffmpeg_destination_preset'].values() for item in sublist]))
                
            if self.settings['ffmpeg_destination_preset'].get() == t('Save to file (Open file browser)'):
                filepath = filedialog.asksaveasfilename(
                    initialdir=self.initialdir_out,
                    title=t('Save file as:'),
                    filetypes=filetypes,
                    defaultextension=defaultextension,
                    parent=self.root
                )
                if filepath:
                    self.settings['ffmpeg_destination'].set(filepath.replace('/','\\'))
                else:
                    self.settings['ffmpeg_destination'].set(f'{get_windows_path("Desktop")}\\%Y-%m-%d_%H-%M-%S{defaultextension}')
                self.initialdir_out = os.path.dirname(self.settings['ffmpeg_destination'].get())
            self.on_value_change(event)
        
    def on_value_change(self, event = None):
        self.process_command()

    def get_file_name(self,destination_str):
        new_path = re.sub(r'%[YmdHMS%-]+',lambda m: datetime.now().strftime(m.group(0)),r'' + destination_str)
        expanded_path = os.path.expandvars(new_path)
        expanded_path = os.path.expanduser(expanded_path)
        if os.path.isabs(expanded_path) and expanded_path[0]!='/':
            return {'is_file':True,'path':expanded_path}
        else:
            return {'is_file':False,'path':destination_str}
            
    def get_format(self,is_file,path,is_multiple):
        from urllib.parse import urlparse
        if is_file:
            ext = os.path.splitext(path)[1]
        else:
            ext = re.findall(r'^(.*?):\/\/', path)[0]
        
        strict = (':strict=experimental' if self.settings['ffmpeg_enable_experiment'].get() else '')
        
        if ext=='.mp4':
            if is_multiple:return 'mp4:movflags=+faststart+frag_keyframe' + strict
            else:return 'mp4 -format_opts movflags=+faststart+frag_keyframe' + strict
        if ext=='.mkv':
            return 'mkv'
        if ext=='srt':
            return 'mpegts'
        if ext=='udp':
            return 'mpegts'
        if ext=='rtmp':
            return 'flv' + strict
        if ext=='rtsp':
            if is_multiple:return 'rtsp:rtsp_transport=tcp' + strict
            else:return 'rtsp -format_opts rtsp_transport=tcp' + strict
        if ext=='rtsp_udp':
            if is_multiple:return 'rtsp:rtsp_transport=udp' + strict
            else:return 'rtsp -format_opts rtsp_transport=udp' + strict
        if ext=='rtsp_tcp':
            if is_multiple:return 'rtsp:rtsp_transport=tcp' + strict
            else:return 'rtsp -format_opts rtsp_transport=tcp' + strict
        if ext=='.ts':
            return 'mpegts'
        if ext=='.m3u8':
            if is_multiple:return 'hls:hls_time=4:hls_list_size=0' + strict
            else:return 'hls -format_opts hls_time=4:hls_list_size=0' + strict
        return ''
        
    def process_destinations(self,destination_str):
        if len(destination_str)==0:return {'is_multiple':False,'ffmpeg_destination_a':'','ffmpeg_destination_b':'','ffmpeg_destination':''}
        try:
            is_multiple = True if destination_str[0] == '[' else False
            if is_multiple:
                final_str = ''
                destinations = re.findall(r'(?<!\\)\[(.*?)(?<!\\)\]', destination_str)
                set_pipe = False
                for destination in destinations:
                    dest = self.get_file_name(destination)
                    if dest['is_file']:
                        final_str = f'{final_str}{("|" if set_pipe else "")}[f={self.get_format(dest["is_file"],dest["path"],True)}]' + dest["path"].replace("\\","\\\\")
                        set_pipe = True
                for destination in destinations:
                    dest = self.get_file_name(destination)
                    if not dest['is_file']:
                        final_str = f'{final_str}{("|" if set_pipe else "")}[f={self.get_format(dest["is_file"],dest["path"],True)}]' + dest["path"].replace("\\","\\\\").replace("rtsp_udp://","rtsp://").replace("rtsp_tcp://","rtsp://")
                        set_pipe = True
                return {'is_multiple':True,'ffmpeg_destination':final_str}
            else:
                dest = self.get_file_name(destination_str)
                return {'is_multiple':False,'ffmpeg_destination_a':self.get_format(dest['is_file'],dest['path'],False),'ffmpeg_destination_b':dest['path'].replace('rtsp_udp://','rtsp://').replace('rtsp_tcp://','rtsp://')}
        except:
            return {'is_multiple':False,'ffmpeg_destination_a':'','ffmpeg_destination_b':destination_str,'ffmpeg_destination':destination_str}
        
    def parse_dimension(self):
        try:
            width, height = self.settings['ffmpeg_dimension'].get().lower().split('x')
            width, height = int(width), int(height)
            if width > 0 and height > 0:
                return width, height
        except Exception:
            pass
        return None

    def parse_number(self, value):
        try:
            return int(float(str(value).strip()))
        except Exception:
            return None

    def process_command(self):
        global virtual_audio_device_id
        is_multi_output = True if (len(self.settings['ffmpeg_destination'].get())>0 and '[' in self.settings['ffmpeg_destination'].get()[0]) else False
        template = self.controls_list[f'tab2_textbox'].get('1.0', tk.END).strip() if is_multi_output else self.controls_list[f'tab1_textbox'].get('1.0', tk.END).strip()

        template = template.replace('{ffmpeg_input_buffer}',self.settings['ffmpeg_input_buffer'].get()).replace('{ffmpeg_vmix_video_device}',self.settings['ffmpeg_vmix_video_device'].get())
        template = template.replace('{ffmpeg_vmix_audio_device}',self.settings['ffmpeg_vmix_audio_device'].get()).replace('{ffmpeg_encoder}',self.settings['ffmpeg_encoder'].get().split(' (')[0])
        template = template.replace('{ffmpeg_dimension}',self.settings['ffmpeg_dimension'].get()).replace('{ffmpeg_output_frame_rate}',self.settings['ffmpeg_output_frame_rate'].get())
        template = template.replace('{ffmpeg_threads}',self.settings['ffmpeg_threads'].get().replace(t('All Available'),'0')).replace('{ffmpeg_profile}',self.settings['ffmpeg_profile'].get())
        template = template.replace('{ffmpeg_preset}',self.settings['ffmpeg_preset'].get()).replace('{ffmpeg_video_bitrate}',self.settings['ffmpeg_video_bitrate'].get() + 'k')
        template = template.replace('{ffmpeg_enable_sound}',('' if self.settings['ffmpeg_enable_sound'].get() else '-an')).replace('{ffmpeg_audio_codec}',self.settings['ffmpeg_audio_codec'].get())
        template = template.replace('{ffmpeg_audio_bitrate}',self.settings['ffmpeg_audio_bitrate'].get() + 'k').replace('{experimental}',('-strict experimental' if self.settings['ffmpeg_enable_experiment'].get() else ''))
        template = template.replace('{ffmpeg_output_flush_packets}',str(int(self.settings['ffmpeg_output_flush_packets'].get()))).replace('{ffmpeg_fifo_queue_size}',self.settings['ffmpeg_fifo_queue_size'].get())
        video_bitrate_value = self.parse_number(self.settings['ffmpeg_video_bitrate'].get())
        template = template.replace('{ffmpeg_hwaccel}',self.get_hwaccel(self.settings['ffmpeg_encoder'].get())).replace('{ffmpeg_video_maxbitrate}',(str(int(video_bitrate_value*1.5)) + 'k') if video_bitrate_value is not None else '')
        
        template = template.replace('{gstreamer_width}',self.settings['ffmpeg_dimension'].get().split('x')[0] if len(self.settings['ffmpeg_dimension'].get().split('x'))>1 else '')
        template = template.replace('{gstreamer_height}',self.settings['ffmpeg_dimension'].get().split('x')[1] if len(self.settings['ffmpeg_dimension'].get().split('x'))>1 else '')
        template = template.replace('{gstreamer_framerate}',self.settings['ffmpeg_output_frame_rate'].get() + '/1')
        template = template.replace('{gstreamer_video_bitrate}',self.settings['ffmpeg_video_bitrate'].get() + '000')
        template = template.replace('{gstreamer_audio_bitrate}',self.settings['ffmpeg_audio_bitrate'].get() + '000')
        if self.settings['ffmpeg_vmix_audio_device'].get()=='Gstreamer system sound output':
            template = template.replace('{gstreamer_audio_device}','wasapisrc loopback=true')
        elif self.settings['ffmpeg_vmix_audio_device'].get()=='Gstreamer system sound input':
            template = template.replace('{gstreamer_audio_device}','directsoundsrc')
        else:
            template = template.replace('{gstreamer_audio_device}',virtual_audio_device_id)
        destination = self.process_destinations(self.settings['ffmpeg_destination'].get())
        if destination['is_multiple']:
            template = template.replace('{loop_destinations}',destination['ffmpeg_destination'])
        else:
            template = template.replace('{ffmpeg_destination_a}',destination['ffmpeg_destination_a'])
            template = template.replace('-fifo_format ',('' if destination['ffmpeg_destination_a'] == '' else '-fifo_format '))
            template = template.replace('{ffmpeg_destination_b}',destination['ffmpeg_destination_b'])
        dimension = self.parse_dimension()
        uses_hls_ladder = '{ffmpeg_dimension_' in template or '{ffmpeg_destination_c' in template or '{ffmpeg_video_bitrate_' in template
        if not is_multi_output and uses_hls_ladder and dimension is not None and video_bitrate_value is not None:
            new_dimension = [dimension[0], dimension[1], dimension[0]/dimension[1]]
            new_bitrate = video_bitrate_value
            new_max_bitrate = int(new_bitrate*1.5)
            path = self.get_file_name(self.settings['ffmpeg_destination'].get())
            if path['is_file']:
                directory = os.path.dirname(path['path'])
                if directory and not directory.endswith('\\'):
                    directory = directory + '\\'
                directory = directory.replace('\\','\\\\')
                res = [4320,2160,1440,1080,720,480,320]
                for i in range(4):
                    template = template.replace('{ffmpeg_dimension_' + str(i) + '}',f'w={new_dimension[0]}:h={new_dimension[1]}').replace('{ffmpeg_dimension_h_' + str(i) + '}',f'{new_dimension[1]}')
                    template = template.replace('{ffmpeg_video_bitrate_' + str(i) + '}',f'{new_bitrate}k').replace('{ffmpeg_video_maxbitrate_' + str(i) + '}',f'{new_max_bitrate}k')
                    template = template.replace('{ffmpeg_destination_c_folder}',directory).replace('{ffmpeg_destination_c}',Path(path['path']).name)
                    template = template.replace('{ffmpeg_destination_d}',Path(path['path']).name.replace('.m3u8','-%v.m3u8'))
                    lower_resolutions = [r for r in res if r < new_dimension[1]]
                    new_new_res = lower_resolutions[0] if lower_resolutions else new_dimension[1]
                    new_bitrate = int(new_bitrate / (new_dimension[1]/new_new_res))
                    new_max_bitrate = int(new_bitrate*1.5)
                    new_dimension[1] = new_new_res
                    new_dimension[0] = int(new_dimension[1]*new_dimension[2])

        self.controls_list['tab0_textbox'].delete('1.0', tk.END)
        self.controls_list['tab0_textbox'].insert('1.0', template)
        
    def get_hwaccel(self,encoder):
        if 'nvenc' in encoder:return '-hwaccel cuda -hwaccel_output_format cuda'
        if 'qsv' in encoder:return '-hwaccel qsv -hwaccel_output_format qsv'
        if 'amf' in encoder:return '-hwaccel d3d11va -hwaccel_output_format d3d11'
        return ''

    def start_ffmpeg(self):
        global ffmpeg_processes
        global ffmpeg_processes_closing_is_running
        if ffmpeg_processes_closing_is_running:
            CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Closing processes in progress please wait and try again.'))
            return
        ffmpeg_command_line = self.controls_list['tab0_textbox'].get('1.0', tk.END).strip()
        try:
            refresh_path()
            if self.settings['ffmpeg_show_window'].get():
                process = subprocess.Popen(f'cmd.exe /k "{ffmpeg_command_line}"', creationflags=subprocess.CREATE_NEW_CONSOLE, env=os.environ.copy())
            else:
                process = subprocess.Popen(f'cmd.exe /c "{ffmpeg_command_line}"',stdin=subprocess.PIPE,creationflags=subprocess.CREATE_NO_WINDOW, env=os.environ.copy())
            tmp_info = f'{t("Profile: ")}{self.settings["ffmpeg_settings_profile"].get()}\r\n\r\n{t("Command : ")}{ffmpeg_command_line}'
            CustomMessageBox(main_root, wait=False ,msg_type='info',title=t('Success'),message=f'{tmp_info}\r\n\r\n {t("Successfully started. You will get a message if process stopped.")}')
            program_name = ''
            with suppress(Exception):
                program_name = os.path.basename(ffmpeg_command_line.split()[0].strip('"')).lower()
            with ffmpeg_processes_lock:
                ffmpeg_processes.append({'process':process,'show_console':self.settings['ffmpeg_show_window'].get(),'time_add':int(time.time()),'ffmpeg_command_line':tmp_info,'program':program_name})
            update_ffmpeg_process_count()
        except Exception as e:
            CustomMessageBox(main_root, wait=False ,msg_type='error',title=t('Error'),message=e)
        return True
        
    def close_ffmpeg(self):
        global ffmpeg_processes_closing_is_running
        if ffmpeg_processes_closing_is_running:return
        ffmpeg_processes_closing_is_running = True
        threading.Thread(target=close_ffmpeg_thread, args=(), daemon=True).start()
          
    def get_ffmpeg_url(self):
        destination_str = self.settings['ffmpeg_destination'].get()
        is_multiple = destination_str.startswith('[')
        final_str = ''
        local_ip = None
        if is_multiple:
            destinations = re.findall(r'(?<!\\)\[(.*?)(?<!\\)\]', destination_str)
            for destination in destinations:
                dest = self.get_file_name(destination)
                final_str = final_str + ('' if final_str=='' else '\r\n\r\n') + dest['path']
                if 'srt://' in dest['path']:
                    try:
                        res_r = re.findall(r'^srt:\/\/(.*?):([0-9]{4,5})?', dest['path'])
                        res = f'IP={res_r[0][0]}   PORT={res_r[0][1]}'
                        final_str = f'{final_str}\r\n{res}'
                    except:
                        continue
        else:
            dest = self.get_file_name(destination_str)
            final_str = dest['path']
            if 'srt://' in dest['path']:
                with suppress(Exception):
                    res_r = re.findall(r'^srt:\/\/(.*?):([0-9]{4,5})?', dest['path'])
                    res = f'IP={res_r[0][0]}   PORT={res_r[0][1]}'
                    final_str = f'{final_str}\r\n{res}'
        import socket
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(('8.8.8.8', 80))
            local_ip = s.getsockname()[0]
            s.close()
        except:
            local_ip = None
        
        if local_ip is not None:
            final_str = final_str.replace('localhost',local_ip).replace('127.0.0.1',local_ip).replace('0.0.0.0',local_ip)
        if 'srt://' in final_str:
            final_str = final_str.replace('mode=listener','mode=caller')
        final_str = final_str.replace('rtsp_udp://','rtsp://').replace('rtsp_tcp://','rtsp://')
       
        CustomMessageBox(
            self.root,
            wait=False,
            msg_type='info',
            title=t('Success'),
            message=final_str,
            _font=(font_family, 12,'bold'),
            wrap=False
        )

def send_q_key_to_childs(parent_hwnd):
    def callback(hwnd, extra):
        with suppress(Exception):
            win32gui.PostMessage(hwnd, win32con.WM_KEYDOWN, 0x51, make_lparam(0x51, MapVirtualKey(0x51, 0)))
            win32gui.PostMessage(hwnd, win32con.WM_KEYUP, 0x51, make_lparam(0x51, MapVirtualKey(0x51, 0)))
        return True
    win32gui.EnumChildWindows(parent_hwnd, callback, None)
    return True

def send_q_key(root_pid):
    pids = {root_pid}
    with suppress(Exception):
        pids.update(child.pid for child in psutil.Process(root_pid).children(recursive=True))
    def callback(hwnd, extra):
        with suppress(Exception):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            if pid in pids:
                send_q_key_to_childs(hwnd)
                win32gui.PostMessage(hwnd, win32con.WM_KEYDOWN, 0x51, make_lparam(0x51, MapVirtualKey(0x51, 0)))
                win32gui.PostMessage(hwnd, win32con.WM_KEYUP, 0x51, make_lparam(0x51, MapVirtualKey(0x51, 0)))
        return True
    win32gui.EnumWindows(callback, None)
    return True

def send_ctrl_c(pid):
    if kernel32.GetConsoleWindow():
        return False
    if not kernel32.AttachConsole(pid):
        return False
    result = False
    try:
        kernel32.SetConsoleCtrlHandler(None, True)
        result = bool(kernel32.GenerateConsoleCtrlEvent(0, 0))
        time.sleep(0.5)
    finally:
        kernel32.FreeConsole()
        kernel32.SetConsoleCtrlHandler(None, False)
    return result

def update_ffmpeg_process_count():
    global ffmpeg_window_is_up
    if not is_main_thread():
        run_on_ui(update_ffmpeg_process_count)
        return
    if tk_ffmpeg_window is None or not ffmpeg_window_is_up:
        return
    try:
        tk_ffmpeg_window.controls_list['ffmpeg_number_processes']['text'] = f'{t("Number of running processes")} : {str(len(ffmpeg_processes))}'
    except Exception:
        ffmpeg_window_is_up = False
        
def close_ffmpeg_thread(wait=True):
    global ffmpeg_processes_closing_is_running
    try:
        with ffmpeg_processes_lock:
            processes = list(ffmpeg_processes)
        if not processes:
            return
        for entry in processes:
            elapsed = int(time.time()) - entry['time_add']
            if elapsed < 3:
                time.sleep(3 - elapsed)
            with suppress(Exception):
                if entry['show_console']:
                    if not send_ctrl_c(entry['process'].pid):
                        send_q_key(entry['process'].pid)
                else:
                    entry['process'].stdin.write(b'q')
                    entry['process'].stdin.flush()
        if wait:
            time.sleep(3)
        for entry in processes:
            with suppress(Exception):
                parent = psutil.Process(entry['process'].pid)
                children = parent.children(recursive=True)
                for proc in children:
                    with suppress(Exception):
                        os.kill(proc.pid,signal.SIGINT)
                time.sleep(1)
                os.kill(parent.pid,signal.SIGINT)
        with ffmpeg_processes_lock:
            for entry in processes:
                if entry in ffmpeg_processes:
                    ffmpeg_processes.remove(entry)
        update_ffmpeg_process_count()
    finally:
        ffmpeg_processes_closing_is_running = False
        

class frame_layout():
    def __init__(self,root):
        self.root = tk.Toplevel(root)
        self.root.withdraw()
        self.visible = False
        self.root.overrideredirect(True)
        self.root.attributes('-transparentcolor', 'white')
        self.root.attributes('-topmost', True)
        self.width = 1
        self.height = 1
        self.x_pos = 0
        self.y_pos = 0
        self.selected_layer = '0'
        self.x_is_clicked = False
        self.root.geometry(f'{self.width}x{self.height}+{self.x_pos}+{self.y_pos}')

        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg='white',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.frame_id = self.canvas.create_rectangle(
            0, 0, self.width-1, self.height-1,
            outline='red',
            width=3
        )

        self.here_button = tk.Button(
            self.root, text=t('here!'), command=self.here_button_click,
            bg='red', activebackground='red', padx=1, pady=1
        )
        self.here_button.bind('<Button-1>', self.set_widget_is_clicked)
        self.here_button.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        self.close_button = tk.Button(
            self.root, text='X', command=self.hide_frame,
            bg='red', activebackground='red', padx=1, pady=1
        )
        self.close_button.bind('<Button-1>', self.set_widget_is_clicked)
        self.close_button.place(relx=1.0, x=-5, y=5, anchor=tk.NE)
        
        self.root.update_idletasks()
        hwnd = int(self.root.wm_frame(), 16)
        current_style = win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE)
        win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE, current_style | win32con.WS_EX_NOACTIVATE | win32con.WS_EX_TOOLWINDOW)
    
    def set_widget_is_clicked(self, event):
        global frame_thread_1
        if frame_thread_1 is not None:
            frame_thread_1.widget_is_clicked = True
        
    def here_button_click(self):
        if self.selected_layer in (None, '', '-1'):
            return

        page = f'http://127.0.0.1:{str(vmix_port)}/api/'
        try:
            response = requests.get(page,timeout=0.5)
        except:
            CustomMessageBox(main_root, wait=False, msg_type='error', title=t('Error'),message=t('Can\'t connect to vMix Web Controller API\nMake sure Web Controller is enable in vMix and the port is') + f' {str(vmix_port)}\n' + t('If the settings are OK, make sure there is no other app listening to the same port.\nOr reboot your computer.'))
            return
        try:
            xmlDoc = ET.fromstring(response.text)
        except ET.ParseError:
            return
        
        activeNode = xmlDoc.find('./active')
        previewNode = xmlDoc.find('./preview')

        if activeNode is None or previewNode is None:return
        try:
            send = f'http://127.0.0.1:{str(vmix_port)}/api/?Function=setmultiviewoverlay&input={activeNode.text}&value={str(int(self.selected_layer)+1)},{previewNode.text}'
            response = requests.get(send, timeout=0.2)
        except:
            return
        
    def show_frame(self, width, height, x, y, selected_layer):
        self.selected_layer = selected_layer
        if self.visible == False or self.width != width or self.height != height or self.x_pos != x or self.y_pos != y:
            self.width = width
            self.height = height
            self.x_pos = x
            self.y_pos = y
            self.visible = True
            run_on_ui(self.apply_show_frame, width, height, x, y)

    def apply_show_frame(self, width, height, x, y):
        if not self.root.winfo_exists():
            return
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        self.canvas.config(width=width, height=height)
        self.canvas.coords(self.frame_id, 0, 0, width-1, height-1)
        self.root.attributes('-transparentcolor', 'white')
        self.root.deiconify()

    def apply_hide_frame(self):
        if self.root.winfo_exists():
            self.root.withdraw()

    def hide_window(self):
        self.visible = False
        run_on_ui(self.apply_hide_frame)

    def hide_frame(self):
        self.hide_window()
        if frame_thread_1 is not None:
            frame_thread_1.stop_frame_reposition()

    def frame_is_visible(self):
        return self.visible
        
    def exit(self):
        self.visible = False
        if self.root.winfo_exists():
            self.root.destroy()
        
class frame_thread(threading.Thread):
    def __init__(self,_layout_frame_window):
        super().__init__()
        self._stop_event = threading.Event()
        mouse.on_click(self.on_mouse_click)
        self.layout_frame_window = _layout_frame_window
        self.selected_layer_input = ''
        self.vmix_hwnd=0
        self.output_hwnd=0
        self.vmix_resolution={'width':0,'height':0}
        self.show_frame_func_isup = False
        self.widget_is_clicked = False
        
    def get_output_window(self,active_window_hwnd):
        output_window = {}
        if active_window_hwnd != self.vmix_hwnd:
            client_left, client_top = win32gui.ClientToScreen(active_window_hwnd, (0, 0))
            windows = self.list_child_windows(active_window_hwnd)
            tmp_left = 0
            for window in windows:
                if window['rect_window'][1]-client_top >= 53 and window['rect_window'][1]-client_top <= 55:
                    if window['client_left']>tmp_left:
                        tmp_left = window['client_left']
                        output_window = window
                        self.vmix_hwnd = active_window_hwnd
                        self.output_hwnd = output_window['hwnd']
        else:
            rect_window = win32gui.GetWindowRect(self.output_hwnd)
            rect_client = win32gui.GetClientRect(self.output_hwnd)
            client_left, client_top = win32gui.ClientToScreen(self.output_hwnd, (0, 0))
            output_window = {
                'hwnd': self.output_hwnd,
                'rect_window':rect_window,
                'rect_client':rect_client,
                'client_left':client_left,
                'client_top':client_top
            }
        return output_window
        
    def show_frame_func_clear(self):
        self.layout_frame_window.hide_window()
        self.show_frame_func_isup = False
        self._stop_event.clear()
            
    def show_frame_func(self,mouse_x,mouse_y):
        self.selected_layer_input = ''
        l_w, l_h, l_x, l_y, window_w, window_h, window_x, window_y = 0,0,0,0,0,0,0,0
        while True:
            with suppress(Exception):
                time.sleep(0.05)
                if not self._stop_event.is_set():
                    active_window_hwnd = win32gui.GetForegroundWindow()
                    active_process_name = psutil.Process(win32process.GetWindowThreadProcessId(active_window_hwnd)[1]).name().lower()
                    if active_process_name == vmix_process_name:
                        active_window_title = win32gui.GetWindowText(active_window_hwnd).lower()
                        if 'vmix' in active_window_title and 'screen' not in active_window_title:
                            output_window = self.get_output_window(active_window_hwnd)
                            if not output_window:continue
                            result = self.get_layer_position_and_number(mouse_x-output_window['rect_window'][0],mouse_y-output_window['rect_window'][1],output_window['rect_client'][2],output_window['rect_client'][3],self.selected_layer_input)
                            if result is None and self.layout_frame_window.frame_is_visible():
                                self.show_frame_func_clear()
                                return
                            elif result is not None:
                                if (result['w'] != l_w or result['h'] != l_h or result['x'] != l_x or result['y'] != l_y
                                        or window_w != output_window['rect_client'][2] or window_h != output_window['rect_client'][3]
                                        or window_x != output_window['rect_window'][0] or window_y != output_window['rect_window'][1]):
                                    l_w, l_h, l_x, l_y = result['w'], result['h'], result['x'] ,result['y']
                                    window_w, window_h, window_x, window_y = output_window['rect_client'][2],output_window['rect_client'][3],output_window['rect_window'][0],output_window['rect_window'][1]
                                    self.layout_frame_window.show_frame(result['w'],result['h'],result['x']+window_x,result['y']+window_y,result['number'])
                                    self.selected_layer_input = result['number']
                        elif self.layout_frame_window.frame_is_visible():
                            self.show_frame_func_clear()
                            return
                    elif self.layout_frame_window.frame_is_visible():
                        self.show_frame_func_clear()
                        return
                else:
                    self.show_frame_func_isup = False
                    self._stop_event.clear()
                    return
        
    def on_mouse_click(self):
        if self.widget_is_clicked:
            self.widget_is_clicked = False
            return
        with suppress(Exception):
            active_window_hwnd = win32gui.GetForegroundWindow()
            active_process_name = psutil.Process(win32process.GetWindowThreadProcessId(active_window_hwnd)[1]).name().lower()
            if active_process_name == vmix_process_name:
                active_window_title = win32gui.GetWindowText(active_window_hwnd).lower()
                if 'vmix' in active_window_title and 'screen' not in active_window_title:
                    output_window = self.get_output_window(active_window_hwnd)
                    if not output_window:
                        return
                    mouse_x = mouse.get_position()[0]
                    mouse_y = mouse.get_position()[1]
                    window_w = output_window['rect_client'][2]
                    window_h = output_window['rect_client'][3]
                    window_x = output_window['rect_window'][0]
                    window_y = output_window['rect_window'][1]
                    if ((mouse_x > window_x and mouse_x < (window_x+window_w)) and (mouse_y > window_y and mouse_y < (window_y+window_h))):
                        if self.show_frame_func_isup:
                            self._stop_event.set()
                            while self.show_frame_func_isup:
                                time.sleep(0.01)
                        self.show_frame_func_isup = True
                        threading.Thread(target=self.show_frame_func,args=(mouse_x,mouse_y), daemon=True).start()
            
    def stop_frame_reposition(self):
        self._stop_event.set()
        
    def stop(self):
        mouse.unhook_all()
        self._stop_event.set()
        
    def list_child_windows(self,parent_hwnd):
        children = []
        
        def callback(hwnd, extra):
            rect_window = win32gui.GetWindowRect(hwnd)
            rect_client = win32gui.GetClientRect(hwnd)
            client_left, client_top = win32gui.ClientToScreen(hwnd, (0, 0))
            children.append({
                'hwnd': hwnd,
                'rect_window':rect_window,
                'rect_client':rect_client,
                'client_left':client_left,
                'client_top':client_top
            })
            return True
        
        win32gui.EnumChildWindows(parent_hwnd, callback, None)
        return children
        
    def get_vmix_resolution(self,vmix_version):
        if self.vmix_resolution['width'] !=0 :return self.vmix_resolution
        base_dir = f'{os.environ.get("LOCALAPPDATA", "")}\\StudioCoast_Pty_Ltd'
        vmix_folders = glob.glob(os.path.join(base_dir, 'vMix64.exe_Url_*'))
        for dynamic_folder in vmix_folders:
            config_path = os.path.join(dynamic_folder, vmix_version, 'user.config')
            if not os.path.exists(config_path):
                continue
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    xmlDoc = ET.fromstring(f.read().strip())
                output_size_setting = xmlDoc.find(".//setting[@name='OutputSize']")
                if output_size_setting is not None and output_size_setting.find('value') is not None:
                    value = output_size_setting.find('value').text
                    width, height = int(value.split('x')[0]), int(value.split('x')[1])
                    if width > 0 and height > 0:
                        self.vmix_resolution['width'] = width
                        self.vmix_resolution['height'] = height
                        return self.vmix_resolution
            except Exception:
                continue
        return self.vmix_resolution
                
    def get_layer_position_and_number(self,mouse_x,mouse_y,window_w,window_h,selected_layer_input):
        topmost_layer = {}
        topmost_layer['number'],topmost_layer['y'],topmost_layer['x'],topmost_layer['w'],topmost_layer['h'] = ['-1',0,0,int(window_w),int(window_h)]
        if selected_layer_input == '-1':
            return topmost_layer
        page = f'http://127.0.0.1:{str(vmix_port)}/api/'
        try:
            response = requests.get(page,timeout=0.2)
        except:
            return topmost_layer
        try:
            xmlDoc = ET.fromstring(response.text)
        except ET.ParseError:
            return topmost_layer
        
        activeNode = xmlDoc.find('./active')
        if activeNode is None or not activeNode.text:
            return topmost_layer
        activeNode = activeNode.text
        inputNode = xmlDoc.find(f'./inputs/input[@number=\'{activeNode}\']')
        if inputNode is None:
            return topmost_layer
        else:
            for overlayNode in inputNode.findall('overlay'):
                if selected_layer_input !='' and overlayNode.get('index') != selected_layer_input:
                    continue
                positionNode = overlayNode.find('position')
                width_is_negative = False
                height_is_negative = False
                layout_is_90 = False
                if positionNode is not None:
                    
                    panX = float(positionNode.attrib['panX']) if 'panX' in positionNode.attrib else 0.0
                    panY = float(positionNode.attrib['panY']) if 'panY' in positionNode.attrib else 0.0
                    zoomX = float(positionNode.attrib['zoomX']) if 'zoomX' in positionNode.attrib else 1.0
                    zoomY = float(positionNode.attrib['zoomY']) if 'zoomY' in positionNode.attrib else 1.0
                    width = float(positionNode.attrib['width']) if 'width' in positionNode.attrib else 1.0
                    height = float(positionNode.attrib['height']) if 'height' in positionNode.attrib else 1.0
                    
                    if (width<0 and height>0) or (width>0 and height<0):
                        version_node = xmlDoc.find('version')
                        resolustion = self.get_vmix_resolution(version_node.text if version_node is not None and version_node.text else '')
                        vmix_res_w=resolustion['width']
                        vmix_res_h=resolustion['height']
                        layout_is_90 = vmix_res_w > 0 and vmix_res_h > 0
                    if not layout_is_90:
                        layout_x = int(((panX+1.0)*(window_w/2)) - ((zoomX*window_w)/2))
                        layout_y = int((window_h) - (((panY+1.0)*(window_h/2)) - ((zoomY*window_h)/2)) - (zoomY*window_h))
                        layout_w = int((zoomX*window_w) - ((layout_x*-1) if layout_x<0 else 0))
                        layout_h = int((zoomY*window_h) - ((layout_y*-1) if layout_y<0 else 0))
                    else:
                        layout_w = int(window_w / (vmix_res_w / ((vmix_res_h / (vmix_res_w/vmix_res_h))*zoomY)))
                        layout_h = int(zoomX*window_h)
                        layout_y = int((window_h) - (((panY+1.0)*(window_h/2)) - ((zoomX*window_h)/2)) - (zoomX*window_h))
                        layout_x = int(((panX+1.0)*(window_w/2)) - (layout_w/2))
                        
                        layout_w = layout_w - ((layout_x*-1) if layout_x<0 else 0)
                        layout_h = layout_h - ((layout_y*-1) if layout_y<0 else 0)

                    if layout_x<0:layout_x=0
                    if layout_y<0:layout_y=0
                    if (layout_x+layout_w)>window_w:
                        layout_w = window_w - layout_x
                    if (layout_y+layout_h)>window_h:
                        layout_h = window_h - layout_y
                    if (selected_layer_input !='') or ((mouse_x > layout_x and mouse_x < (layout_x+layout_w)) and (mouse_y > layout_y and mouse_y < (layout_y+layout_h))):
                        topmost_layer['number'] = overlayNode.get('index')
                        topmost_layer['x'],topmost_layer['y'],topmost_layer['w'],topmost_layer['h'] = [int(layout_x),int(layout_y),int(layout_w),int(layout_h)]
                        continue
                else:
                    topmost_layer['number'] = overlayNode.get('index')
                    topmost_layer['x'],topmost_layer['y'],topmost_layer['w'],topmost_layer['h'] = [0,0,int(window_w),int(window_h)]
            if selected_layer_input!='' and topmost_layer['number']!=selected_layer_input:
                return None
            else:
                return topmost_layer

def show_ffmpeg_window_tray():
    global tk_ffmpeg_window
    tk_ffmpeg_window = ffmpeg_window(main_root)

def show_fullscreen_window_tray():
    global tk_fullscreen_window
    tk_fullscreen_window = fullscreen_window(main_root)
    
def show_pdf2png_window_tray():
    global tk_pdf2png_window
    tk_pdf2png_window = pdf2png_window(main_root)
    
def open_web(item):
    import webbrowser
    import shutil
    if item=='vmix-helper':
        webbrowser.open('https://github.com/aymanqama/vmix-helper', new=1)
        return
    if item=='cws':
        webbrowser.open('https://chromewebstore.google.com/detail/vmix-helper-video-downloa/epgfcmgiliokcdkgbkcoaldaagmhimoi', new=1)
        return
    if item=='vad':
        webbrowser.open('https://vb-audio.com/Cable/index.htm', new=1)
        CustomMessageBox(main_root,wait=False,title=t('Info'),message=t('Download and extract and run VBCABLE_Driver_Pack*.zip.'))
        return
    if item=='mfc':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install Media Foundation Codecs ?'))
        if response:
            commands = '''-NoProfile -ExecutionPolicy Bypass -Command "
            $zipPath = $env:TEMP + '\\mf.zip';
            $extrPath = $env:TEMP + '\\mf_Codecs';
            curl.exe -L https://raw.githubusercontent.com/aymanqama/vmix-helper/refs/heads/main/mf/mf.bin -o $zipPath;
            if ($LASTEXITCODE -eq 0) {
                Install-Module -Name 7Zip4Powershell -Force
                Expand-7Zip -ArchiveFileName $zipPath -TargetPath $env:TEMP -Password abcdefghijklmnopqrstuvwxyz
                Get-ChildItem -Path $extrPath -Filter '*.Appx*' | ForEach-Object {
                    try {
                        Write-Host 'Trying to install' $_.FullName -ForegroundColor Green;
                        Add-AppxPackage -Path $_.FullName -ErrorAction Stop;
                        Write-Host 'installed successfully' -ForegroundColor Green;
                    } catch {
                        Write-Host 'Failed to install' -ForegroundColor Red;
                        Write-Host $_.Exception.Message -ForegroundColor Red;
                    }
                }
                exit 0;
            }
            pause;
			exit 1;
            "'''
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    refresh_path()
    if shutil.which('winget.exe') is None:
        response = messagebox.askyesno(t('Confirmation'), t('winget.exe not found do you want to install it ?'))
        if response:
            commands = '''-NoProfile -ExecutionPolicy Bypass -Command "
            Install-PackageProvider -Name NuGet -Force;
            Install-Module -Name Microsoft.WinGet.Client -Force -Repository PSGallery;
            Repair-WinGetPackageManager -Force -AllUsers;
            winget settings --enable BypassCertificatePinningForMicrosoftStore;
            Add-AppxPackage -Path 'https://cdn.winget.microsoft.com/cache/source.msix';
            "'''
            try:
                sp = shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL, fMask=64)
            except Exception as e:
                CustomMessageBox(main_root, msg_type='error', title=t('Error'), message=e)
                return
            h_process = sp.get("hProcess")
            if h_process:
                def wait_for_winget():
                    win32event.WaitForSingleObject(h_process, win32event.INFINITE)
                    exitcode = win32process.GetExitCodeProcess(h_process)
                    h_process.Close()
                    refresh_path()
                    if exitcode == 0 and shutil.which('winget.exe') is not None:
                        run_on_ui(open_web, item)
                threading.Thread(target=wait_for_winget, daemon=True).start()
        return
    if item=='vdd':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install Virtual Display Driver ?'))
        if response:
            devices_ids, current_status = get_vdd_devices()
            add_device = ''
            if not devices_ids:
                add_device = '''
                $installPath = $env:TEMP + '\\silent-install.ps1';
                Invoke-WebRequest -Uri https://raw.githubusercontent.com/VirtualDrivers/Virtual-Display-Driver/master/Community%20Scripts/silent-install.ps1 -OutFile $installPath;
                & $installPath;
                '''
            commands = f'''-NoProfile -ExecutionPolicy Bypass -Command "
            winget install -e --id VirtualDrivers.Virtual-Display-Driver --scope machine --accept-source-agreements --accept-package-agreements --force;
            if ($LASTEXITCODE -eq 0) {{
                $env:Path = [System.Environment]::ExpandEnvironmentVariables([System.Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [System.Environment]::GetEnvironmentVariable('Path','User'))
                $wsh = New-Object -ComObject WScript.Shell;
                $s = $wsh.CreateShortcut([Environment]::GetFolderPath('Desktop') + '\\VDD Control.lnk');
                $s.TargetPath = (Get-Item (Get-Command 'VDD Control.exe' -ErrorAction SilentlyContinue).Source).Target[0];
                $s.Save();
                {add_device}
                exit 0;
            }}
            pause;
			exit 1;
            "'''
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='ffmpeg':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install ffmpeg ?'))
        if response:
            commands = '-NoProfile -ExecutionPolicy Bypass -Command "winget install -e --id Gyan.FFmpeg --scope machine --accept-source-agreements --accept-package-agreements --force"'
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='klcp':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install K-Lite Codec Pack (Mega) ?'))
        if response:
            commands = '-NoProfile -ExecutionPolicy Bypass -Command "winget install -e --id CodecGuide.K-LiteCodecPack.Mega --scope machine --accept-source-agreements --accept-package-agreements --force"'
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='gst':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install Gstreamer ?'))
        if response:
            commands = '''-NoProfile -ExecutionPolicy Bypass -Command "
            winget install -e --id gstreamerproject.gstreamer --location 'C:\\gstreamer' --scope machine --accept-source-agreements --accept-package-agreements --force;
            if ($LASTEXITCODE -eq 0) {
                $var = $env:Path.TrimEnd(';') + ';C:\\gstreamer\\bin';
                setx /m PATH $var;
            }
            "'''
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='vlc':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install VLC media player ?'))
        if response:
            commands = '-NoProfile -ExecutionPolicy Bypass -Command "winget install -e --id VideoLAN.VLC --scope machine --accept-source-agreements --accept-package-agreements --force"'
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='mmtx':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install mediamtx ?'))
        if response:
            commands = '-NoProfile -ExecutionPolicy Bypass -Command "winget install -e --id bluenviron.mediamtx --scope machine --accept-source-agreements --accept-package-agreements --force"'
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    if item=='wndh':
        response = messagebox.askyesno(t('Confirmation'), t('Are you sure you want to install Windhawk ?'))
        if response:
            commands = '-NoProfile -ExecutionPolicy Bypass -Command "winget install -e --id RamenSoftware.Windhawk --scope machine --accept-source-agreements --accept-package-agreements --force"'
            shell.ShellExecuteEx(lpVerb='runas', lpFile='powershell.exe', lpParameters=commands, nShow=win32con.SW_SHOWNORMAL)
        return
    
def check_startup():
    global enable_startup
    enable_startup = os.path.exists(os.path.join(os.environ['APPDATA'], 
                               'Microsoft', 'Windows', 'Start Menu', 
                               'Programs', 'Startup','vmix-helper.lnk'))
    
def enable_startup_shortcut():
    global enable_startup
    enable_startup = not enable_startup
    if enable_startup:
        create_startup_shortcut()
    else:
        delete_startup_shortcut()

def powershell_quote(value):
    return "'" + str(value).replace("'", "''") + "'"

def create_startup_shortcut():
    if IS_EXE:
        target_file = app_exe_path()
        arguments = ''
    else:
        folder, name = os.path.split(sys.executable)
        pythonw_path = os.path.join(folder, 'pythonw.exe')
        target_file = pythonw_path if os.path.exists(pythonw_path) else sys.executable
        arguments = subprocess.list2cmdline([os.path.abspath(sys.argv[0])])
    working_directory = os.path.dirname(target_file if IS_EXE else os.path.abspath(sys.argv[0]))
    ps_script = f'''
    $shortcutName = "vmix-helper.lnk"
    $startupFolder = [System.Environment]::GetFolderPath("Startup")
    $WScriptShell = New-Object -ComObject WScript.Shell
    $shortcut = $WScriptShell.CreateShortcut("$startupFolder\\$shortcutName")
    $shortcut.TargetPath = {powershell_quote(target_file)}
    $shortcut.Arguments = {powershell_quote(arguments)}
    $shortcut.WorkingDirectory = {powershell_quote(working_directory)}
    $shortcut.Save()
    Write-Output "Shortcut created at $startupFolder\\$shortcutName"
    '''
    process = subprocess.Popen(['powershell', '-Command', ps_script],creationflags=subprocess.CREATE_NO_WINDOW)

def delete_startup_shortcut():
    ps_script = f'''
    $shortcutName = "vmix-helper.lnk"
    $startupFolder = [System.Environment]::GetFolderPath("Startup")
    Remove-Item -Path "$startupFolder\\$shortcutName"
    '''
    process = subprocess.Popen(['powershell', '-Command', ps_script],creationflags=subprocess.CREATE_NO_WINDOW)

def save_settings_tofile():
    global menu_settings
    global virtual_audio_device_id
    with suppress(Exception):
        with open(os.path.expanduser('~\\vmix-helper.set'), 'wb') as f:
            pickle.dump({'menu_settings':menu_settings,'virtual_audio_device_id':virtual_audio_device_id}, f)
        
def load_settings_fromfile():
    global menu_settings
    global virtual_audio_device_id
    with suppress(Exception):
        with open(os.path.expanduser('~\\vmix-helper.set'), 'rb') as f:
            tmp_settings = pickle.load(f)
        menu_settings = copy.deepcopy(tmp_settings['menu_settings'])
        virtual_audio_device_id = tmp_settings['virtual_audio_device_id']

def get_virtual_audio_device_id():
    global virtual_audio_device_id
    device_name = 'CABLE Output (VB-Audio Virtual Cable)'
    try:
        refresh_path()
        process = subprocess.Popen(['gst-device-monitor-1.0.exe', 'Audio/Source'], 
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        stdout, stderr = process.communicate()
    except:
        return
    device_start=0
    device_end=0
    while True:
        device_start = stdout.find(f'name  : {device_name}',device_end)
        if device_start == -1:
            virtual_audio_device_id = ''
            save_settings_tofile()
            return
        device_end = stdout.find('...',device_start)
        if device_end == -1:
            virtual_audio_device_id = ''
            save_settings_tofile()
            return
        strid_start = stdout.find('device.strid = ',device_start,device_end)
        if strid_start ==-1:continue
        strid_start = strid_start + len('device.strid = ')
        strid_end = stdout.find('\n', strid_start)
        virtual_audio_device_id = f'wasapisrc device={stdout[strid_start:strid_end].strip()}'
        save_settings_tofile()
        return
    virtual_audio_device_id = ''
    save_settings_tofile()

def monitor_ffmpeg_processes():
    global main_root
    global ffmpeg_processes
    global tk_ffmpeg_window
    global ffmpeg_window_is_up
    global ffmpeg_processes_closing_is_running
    while True:
        try:
            update_ffmpeg_process_count()
            if not ffmpeg_processes or ffmpeg_processes_closing_is_running:
                time.sleep(2)
                continue
            time.sleep(0.5)
            if not ffmpeg_processes or ffmpeg_processes_closing_is_running:
                continue
            with ffmpeg_processes_lock:
                processes = list(ffmpeg_processes)
            for entry in processes:
                if ffmpeg_processes_closing_is_running:
                    break
                elapsed = int(time.time()) - entry['time_add']
                if elapsed < 3:
                    time.sleep(3 - elapsed)
                process_is_up = False
                try:
                    parent = psutil.Process(entry['process'].pid)
                    all_procs = parent.children(recursive=True) + [parent]
                    program_name = entry.get('program', '')
                    if program_name:
                        for proc in all_procs:
                            with suppress(psutil.Error):
                                if program_name in proc.name().lower():
                                    process_is_up = True
                                    break
                    else:
                        process_is_up = parent.is_running()
                except psutil.Error:
                    process_is_up = False
                if not process_is_up:
                    with ffmpeg_processes_lock:
                        if entry not in ffmpeg_processes:
                            continue
                        ffmpeg_processes.remove(entry)
                    update_ffmpeg_process_count()
                    CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=f'{entry["ffmpeg_command_line"]}\r\n\r\n {t("Stopped running.")}')
        except Exception:
            time.sleep(1)
            continue
def get_all_screens_basic():
    all_monitors = []
    
    with suppress(Exception):
        monitor_handles = win32api.EnumDisplayMonitors()
        
        for i, (hMonitor, hdcMonitor, rect) in enumerate(monitor_handles):
            info = win32api.GetMonitorInfo(hMonitor)
            monitor_rect = info['Monitor']
                
            width = monitor_rect[2] - monitor_rect[0]
            height = monitor_rect[3] - monitor_rect[1]
            
            all_monitors.append(f'{monitor_rect[0]}x{monitor_rect[1]}x{width}x{height}')
    
    return all_monitors
    
def get_all_screens_connected():
    
    def get_monitor_name_string(device_name):
        i = 0
        while True:
            try:
                display_device = win32api.EnumDisplayDevices(None, i, 0)
                if display_device.DeviceName == device_name:
                    return display_device.DeviceString
                i += 1
            except:
                break
        return ''
        
    def get_monitor_friendly_name(adapter_id, target_id):
        device_name = DISPLAYCONFIG_TARGET_DEVICE_NAME()
        device_name.header.size = ctypes.sizeof(DISPLAYCONFIG_TARGET_DEVICE_NAME)
        device_name.header.type = 2
        device_name.header.adapterId = adapter_id
        device_name.header.id = target_id
        
        error = ctypes.windll.user32.DisplayConfigGetDeviceInfo(ctypes.byref(device_name))
        if error != 0:
            return f"Unknown (Error: {error})"
        return device_name.monitorFriendlyDeviceName
        
    def gpu_info(x,y):
        try:
            info = win32api.GetMonitorInfo(win32api.MonitorFromPoint((x+1, y+1), 2))
            return info['Flags'] & win32con.MONITORINFOF_PRIMARY,get_monitor_name_string(info['Device'])
        except:
            return 0,''
            
    path_count = wintypes.UINT()
    mode_count = wintypes.UINT()
    
    error = ctypes.windll.user32.GetDisplayConfigBufferSizes(
        0x00000002, 
        ctypes.byref(path_count), 
        ctypes.byref(mode_count)
    )
    if error != 0:
        raise ctypes.WinError(error)

    paths = (DISPLAYCONFIG_PATH_INFO * path_count.value)()
    modes = (DISPLAYCONFIG_MODE_INFO * mode_count.value)()

    error = ctypes.windll.user32.QueryDisplayConfig(
        0x00000002,
        ctypes.byref(path_count),
        paths,
        ctypes.byref(mode_count),
        modes,
        None
    )
    if error != 0:
        raise ctypes.WinError(error)

    all_scr = []
    friendly_name = ''
    for i in range(mode_count.value):
        if modes[i].infoType == 2:
            friendly_name = get_monitor_friendly_name(modes[i].adapterId, modes[i].id)
        else:
            name = f'{modes[i].modeInfo.sourceMode.position.x}x{modes[i].modeInfo.sourceMode.position.y}x{modes[i].modeInfo.sourceMode.width}x{modes[i].modeInfo.sourceMode.height}'
            is_primary,gpu_name = gpu_info(modes[i].modeInfo.sourceMode.position.x,modes[i].modeInfo.sourceMode.position.y)
            all_scr.append({
                'name': name,
                'name_string': gpu_name,
                'width': modes[i].modeInfo.sourceMode.width,
                'height': modes[i].modeInfo.sourceMode.height,
                'x': modes[i].modeInfo.sourceMode.position.x,
                'y': modes[i].modeInfo.sourceMode.position.y,
                'is_primary': is_primary,
                'monitor_name':friendly_name
            })
    return all_scr
    
def update_python_modules():
    mods = 'psutil pystray requests yt-dlp[default,curl-cffi] yt-dlp-ejs mouse pymupdf pywin32 langcodes'
    pip_line = subprocess.list2cmdline([*pip_command(), 'install', '--upgrade', *mods.split()])
    message = t("vMix Helper installing required python module")
    process = subprocess.Popen(f'cmd.exe /c "echo {message} {mods} && {pip_line}"',creationflags=subprocess.CREATE_NEW_CONSOLE)
    process.wait()
    restart_application()

def is_fullscreen_ffplay_process(process):
    try:
        if process.name().lower() != 'ffplay.exe':
            return False
        command_line = ' '.join(process.cmdline()).lower()
        return '-f dshow' in command_line and 'video=vmix video' in command_line
    except psutil.Error:
        return False

def close_all_full_screens():
    global fullscreen_ffplay
    for monitor in list(fullscreen_ffplay.keys()):
        with suppress(Exception):
            os.kill(fullscreen_ffplay[monitor]['process'].pid,signal.SIGINT)
        with suppress(KeyError):
            del fullscreen_ffplay[monitor]
    for process in psutil.process_iter():
        if is_fullscreen_ffplay_process(process):
            with suppress(Exception):
                os.kill(process.pid,signal.SIGINT)

def on_systray_click_editscript():
    subprocess.Popen(["notepad.exe", __file__])
        
def build_menu():
    global icon
    global version
    global systray
    with suppress(Exception):
        systray.stop()
        systray = None
    systray = pystray.Icon(
        f'vMix Helper {version}',
        icon,
        f'vMix Helper {version}',
        menu=pystray.Menu(
            pystray.MenuItem(t('About'), ui(on_systray_click_about)),
            pystray.MenuItem(t('Edit the script code'), on_systray_click_editscript),
            pystray.MenuItem(t('Update python required modules'), in_thread(update_python_modules)),
            pystray.MenuItem(t('Run on startup'),enable_startup_shortcut,checked=lambda item: enable_startup),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('FFmpeg/Gstreamer (Test)'), ui(show_ffmpeg_window_tray)),
            pystray.MenuItem(t('Convert PDF to Pictures'), ui(show_pdf2png_window_tray)),
            pystray.MenuItem(t('HTTP file server to receive files'), run_server,checked=lambda item: http_server_is_running),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Tools to install'), pystray.Menu(
                pystray.MenuItem(t('Virtual Display Driver'), ui(open_web, 'vdd')),
                pystray.MenuItem(t('VB-CABLE Virtual Audio Device'), ui(open_web, 'vad')),
                pystray.MenuItem(t('FFmpeg'), ui(open_web, 'ffmpeg')),
                pystray.MenuItem(t('K-Lite Codec Pack'), ui(open_web, 'klcp')),
                pystray.MenuItem(t('Gstreamer'), ui(open_web, 'gst')),
                pystray.MenuItem(t('VLC'), ui(open_web, 'vlc')),
                pystray.MenuItem(t('MediaMTX'), ui(open_web, 'mmtx')),
                pystray.MenuItem(t('Windhawk'), ui(open_web, 'wndh')),
                pystray.MenuItem(t('Media Foundation Codecs For Windows 10 and 11'), ui(open_web, 'mfc')),
                pystray.MenuItem(t('vMix-Helper Video Downloader Chrome/Edge Extension'), ui(open_web, 'cws'))
            )),
            pystray.MenuItem(t('Fullscreen'), pystray.Menu(
                pystray.MenuItem(t('Fullscreen'),ui(show_fullscreen_window_tray)),
                pystray.MenuItem(t('Close all full screens'),in_thread(close_all_full_screens))
            )),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Patch vMix settings'), ui(on_systray_click_patch_settings)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Video downloader (YouTube/TikTok/etc)'), ui(start_yt_dlp)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Enable Virtual Display'), in_thread(on_systray_click_enable_vdd),checked=lambda item: enable_vdd),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Stop Powerpoint/Photos input from autoplay when transition'), ui(on_systray_click_disable_powerpoint_play),checked=lambda item: menu_settings['enable_auto_powerpoint_pause']),
            pystray.MenuItem(t('Enable layers selection by mouse'), ui(on_systray_click_enable_framing_layers),checked=lambda item: menu_settings['enable_framing_layout_on_click_output_window']),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Reset and pause all inputs') + '\t' + restart_inputs_shortcut, in_thread(restart_inputs, None)),
            pystray.MenuItem(t('Reset and pause all inputs exclude Active') + '\t' + restart_inputs_exclude_active_shortcut, in_thread(restart_inputs_exclude, None)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(t('Exit'), on_systray_click_exit)
        )
    )
    systray.run_detached()

def close_server():
    global http_server
    with suppress(Exception):
        http_server.shutdown()
        http_server.server_close()
        http_server = None
    
def run_server():
    global http_server_is_running
    if http_server_is_running:
        if http_server is not None:
            threading.Thread(target=close_server, args=(), daemon=True).start()
        http_server_is_running = False
    else:
        threading.Thread(target=run_server_thread_1, args=(), daemon=True).start()
    with suppress(Exception):
        systray.update_menu()
    
HTTP_UPLOAD_PAGE = r'''<!DOCTYPE html>
<html>
<head>
    <title>@@T_UPLOAD@@</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f9f9f9; }
        .container { max-width: 500px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .btn { font-size: 18px; padding: 10px 20px; cursor: pointer; border-radius: 4px; border: 1px solid #ccc; background: #e1e1e1; }
        .btn:disabled { opacity: 0.5; cursor: default; }
        .btn-submit { background: #007bff; color: white; border: none; margin-top: 15px; width: 100%; }
        .btn-submit:hover:enabled { background: #0056b3; }
        .btn-cancel { margin-top: 12px; width: 100%; font-size: 16px; }
        #progress-container { display: none; margin-top: 20px; }
        .progress-head { display: flex; justify-content: space-between; gap: 10px; font-weight: bold; }
        .current-file { margin-top: 4px; font-size: 14px; color: #555; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
        .progress-bar-wrapper { background: #eee; border-radius: 4px; overflow: hidden; margin-top: 5px; }
        .progress-bar { height: 20px; width: 0%; background: #28a745; transition: width 0.2s linear; }
        .progress-bar.paused { background: #e0a800; }
        .stats { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 6px 14px; margin-top: 8px; font-size: 15px; color: #333; font-variant-numeric: tabular-nums; }
        .stats b { color: #000; }
        .note { margin-top: 10px; font-size: 14px; color: #555; }
        .warn { color: #c77700; }
        #status { margin-top: 15px; font-weight: bold; }
        .success { color: green; }
        .error { color: red; }
    </style>
</head>
<body>
    <div class="container">
        <h2>@@T_UPLOAD_FILES@@</h2>

        <form id="uploadForm">
            <button type="button" class="btn" id="choose-btn" onclick="document.getElementById('filesid').click()">@@T_CHOOSE_FILES@@</button>
            <input type="file" name="files" style="display:none;" id="filesid" multiple required>
            <div id="files_name"><br><label>@@T_NO_FILES@@</label></div>

            <input type="submit" id="submit-btn" class="btn btn-submit" value="@@T_UPLOAD@@">
        </form>

        <div id="progress-container">
            <div class="progress-head"><span id="progress-label"></span><span id="progress-bytes"></span></div>
            <div id="current-file" class="current-file"></div>
            <div class="progress-bar-wrapper">
                <div id="progress-bar" class="progress-bar"></div>
            </div>
            <div class="stats">
                <span>@@T_SPEED@@: <b id="speed">--</b></span>
                <span>@@T_ETA@@: <b id="eta">--:--</b></span>
                <span>@@T_ELAPSED@@: <b id="elapsed">00:00</b></span>
            </div>
            <div id="resume-note" class="note"></div>
            <div id="wake-note" class="note"></div>
            <button type="button" id="cancel-btn" class="btn btn-cancel">@@T_CANCEL@@</button>
        </div>
        <div id="status"></div>
    </div>

    <script>
        const T = @@T_JSON@@;
        const KEEP_AWAKE_VIDEO = 'data:video/mp4;base64,@@KEEP_AWAKE_VIDEO@@';
        const CHUNK_SIZE = 8 * 1024 * 1024;
        const STALL_SECONDS = 20;
        const MAX_RETRY_DELAY = 10000;

        const $ = id => document.getElementById(id);
        const fileInput = $('filesid'), filesNameDiv = $('files_name'), form = $('uploadForm');
        const submitBtn = $('submit-btn'), chooseBtn = $('choose-btn'), cancelBtn = $('cancel-btn');
        const progressContainer = $('progress-container'), progressBar = $('progress-bar');
        const progressLabel = $('progress-label'), progressBytes = $('progress-bytes'), currentFileEl = $('current-file');
        const speedEl = $('speed'), etaEl = $('eta'), elapsedEl = $('elapsed');
        const resumeNote = $('resume-note'), wakeNote = $('wake-note'), statusDiv = $('status');

        function escapeHtml(text) {
            return String(text).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
        }
        function formatBytes(bytes) {
            const units = ['B', 'KB', 'MB', 'GB', 'TB'];
            let i = 0;
            while (bytes >= 1024 && i < units.length - 1) { bytes /= 1024; i++; }
            return (i === 0 ? bytes.toFixed(0) : bytes.toFixed(bytes < 10 ? 2 : 1)) + ' ' + units[i];
        }
        function formatTime(seconds) {
            if (!isFinite(seconds) || seconds < 0) return '--:--';
            seconds = Math.round(seconds);
            const h = Math.floor(seconds / 3600), m = Math.floor((seconds % 3600) / 60), s = seconds % 60;
            const pad = n => String(n).padStart(2, '0');
            return (h > 0 ? h + ':' + pad(m) : pad(m)) + ':' + pad(s);
        }
        function showNoFiles() {
            filesNameDiv.innerHTML = '<br><label>' + escapeHtml(T.no_files) + '</label>';
        }

        const keepAwake = {
            wanted: false,
            sentinel: null,
            video: null,
            start() { this.wanted = true; this.acquire(); },
            acquire() {
                if (window.isSecureContext && 'wakeLock' in navigator) {
                    navigator.wakeLock.request('screen').then(sentinel => {
                        if (!this.wanted) { sentinel.release().catch(() => {}); return; }
                        this.sentinel = sentinel;
                        sentinel.addEventListener('release', () => { this.sentinel = null; });
                        wakeNote.textContent = T.wake_on;
                    }).catch(() => this.playVideo());
                } else {
                    this.playVideo();
                }
            },
            playVideo() {
                if (!this.video) {
                    const v = document.createElement('video');
                    v.setAttribute('playsinline', '');
                    v.setAttribute('muted', '');
                    v.muted = true;
                    v.loop = true;
                    v.setAttribute('aria-hidden', 'true');
                    v.style.cssText = 'position:fixed;right:0;bottom:0;width:2px;height:2px;opacity:0.01;pointer-events:none;';
                    v.src = KEEP_AWAKE_VIDEO;
                    document.body.appendChild(v);
                    this.video = v;
                }
                wakeNote.textContent = T.wake_hint;
                const played = this.video.play();
                if (played && played.catch) played.catch(() => {});
            },
            stop() {
                this.wanted = false;
                if (this.sentinel) { this.sentinel.release().catch(() => {}); this.sentinel = null; }
                if (this.video) this.video.pause();
                wakeNote.textContent = '';
            }
        };

        fileInput.addEventListener('change', function () {
            if (this.files.length === 0) { showNoFiles(); return; }
            let total = 0;
            let res = '<br><strong>' + escapeHtml(T.selected) + '</strong><br>';
            for (let i = 0; i < this.files.length; i++) {
                total += this.files[i].size;
                res += escapeHtml(this.files[i].name) + ' (' + formatBytes(this.files[i].size) + ')<br>';
            }
            if (this.files.length > 1) res += '<strong>' + formatBytes(total) + '</strong><br>';
            filesNameDiv.innerHTML = res;
        });

        let session = null;

        class FatalError extends Error {}

        function request(method, url, body, contentType, onProgress) {
            return new Promise((resolve, reject) => {
                const x = new XMLHttpRequest();
                session.xhr = x;
                session.xhrIsUpload = !!onProgress;
                x.open(method, url, true);
                if (contentType) x.setRequestHeader('Content-Type', contentType);
                if (onProgress) x.upload.onprogress = onProgress;
                x.onload = () => {
                    session.xhr = null;
                    let data = null;
                    try { data = JSON.parse(x.responseText); } catch (e) {}
                    resolve({status: x.status, data: data});
                };
                x.onerror = () => { session.xhr = null; reject(new Error('network')); };
                x.onabort = () => { session.xhr = null; reject(new Error('aborted')); };
                x.send(body);
            });
        }

        async function readSlice(blob) {
            if (blob.arrayBuffer) return new Uint8Array(await blob.arrayBuffer());
            return new Promise((resolve, reject) => {
                const reader = new FileReader();
                reader.onload = () => resolve(new Uint8Array(reader.result));
                reader.onerror = () => reject(reader.error);
                reader.readAsArrayBuffer(blob);
            });
        }

        async function fileFingerprint(file) {
            let hash = 0x811c9dc5;
            const add = bytes => {
                for (let i = 0; i < bytes.length; i++) {
                    hash ^= bytes[i];
                    hash = Math.imul(hash, 0x01000193) >>> 0;
                }
            };
            try {
                add(await readSlice(file.slice(0, 65536)));
                if (file.size > 65536) add(await readSlice(file.slice(Math.max(65536, file.size - 65536))));
            } catch (e) {
                throw new FatalError(T.file_unreadable);
            }
            return hash.toString(16).padStart(8, '0');
        }

        async function uploadFile(file) {
            const fingerprint = await fileFingerprint(file);
            const init = await request('POST', '/upload/init',
                JSON.stringify({name: file.name, size: file.size, fingerprint: fingerprint}), 'application/json');
            if (init.status !== 200 || !init.data) {
                if (init.data && init.data.error && init.status < 500) throw new FatalError(init.data.error);
                throw new Error('init failed');
            }
            session.uploadId = init.data.id;
            session.offset = init.data.offset;
            if (init.data.done) return init.data.name;
            if (session.offset > 0 && !session.announcedResume) {
                resumeNote.textContent = T.resuming + ' ' + formatBytes(session.offset);
                session.announcedResume = true;
            }

            let noProgressReplies = 0;
            while (session.offset < file.size) {
                const start = session.offset;
                const end = Math.min(start + CHUNK_SIZE, file.size);
                session.chunkLoaded = 0;
                const reply = await request('PUT', '/upload/' + session.uploadId + '?offset=' + start,
                    file.slice(start, end), 'application/octet-stream', onProgress);
                session.chunkLoaded = 0;
                if (reply.status === 200 && reply.data) {
                    if (reply.data.offset <= start) {
                        if (++noProgressReplies >= 3) throw new FatalError(T.file_unreadable);
                    } else {
                        noProgressReplies = 0;
                        session.retryDelay = 1000;
                    }
                    session.offset = reply.data.offset;
                    if (reply.data.done) return reply.data.name;
                } else if (reply.status === 409 && reply.data && typeof reply.data.offset === 'number') {
                    session.offset = reply.data.offset;
                } else if (reply.data && reply.data.error && reply.status !== 404 && reply.status !== 503) {
                    throw new FatalError(reply.data.error);
                } else {
                    throw new Error('chunk failed: ' + reply.status);
                }
            }
            throw new Error('server did not confirm the end of the file');
        }

        function onProgress(e) {
            const now = performance.now();
            const delta = e.loaded - session.chunkLoaded;
            if (delta > 0) {
                session.sent += delta;
                session.lastProgressAt = now;
            }
            session.chunkLoaded = e.loaded;
            render();
        }

        function waitForRetry() {
            session.paused = true;
            render();
            return new Promise(resolve => {
                const go = () => {
                    clearTimeout(session.retryTimer);
                    session.wakeUp = null;
                    session.paused = false;
                    session.lastProgressAt = performance.now();
                    resolve();
                };
                session.wakeUp = go;
                session.retryTimer = setTimeout(go, session.retryDelay);
                session.retryDelay = Math.min(session.retryDelay * 2, MAX_RETRY_DELAY);
            });
        }

        function resumeNow() {
            if (!session || session.cancelled) return;
            if (session.wakeUp) {
                session.wakeUp();
            } else if (session.xhr && session.xhrIsUpload && performance.now() - session.lastProgressAt > 3000) {
                session.xhr.abort();
            }
        }
        document.addEventListener('visibilitychange', () => {
            if (document.visibilityState !== 'visible') return;
            if (keepAwake.wanted && !keepAwake.sentinel) keepAwake.acquire();
            resumeNow();
        });
        window.addEventListener('online', resumeNow);
        window.addEventListener('pageshow', resumeNow);
        window.addEventListener('beforeunload', e => {
            if (session) { e.preventDefault(); e.returnValue = ''; }
        });

        function render() {
            if (!session) return;
            const now = performance.now();
            const total = session.totalBytes || 1;
            const file = session.files[session.index];
            const loaded = Math.min(total, session.doneBytes + (file ? session.offset + session.chunkLoaded : 0));
            const percent = (loaded / total) * 100;
            progressBar.style.width = percent.toFixed(1) + '%';
            progressBar.className = 'progress-bar' + (session.paused ? ' paused' : '');
            progressBytes.textContent = formatBytes(loaded) + ' ' + T.of + ' ' + formatBytes(session.totalBytes);
            elapsedEl.textContent = formatTime((now - session.startedAt) / 1000);
            if (file) {
                currentFileEl.textContent = (session.files.length > 1 ? '(' + (session.index + 1) + '/' + session.files.length + ') ' : '') + file.name;
            }
            const dt = (now - session.windowStart) / 1000;
            if (dt >= 1) {
                const current = (session.sent - session.windowSent) / dt;
                session.speed = session.speed > 0 ? session.speed * 0.6 + current * 0.4 : current;
                session.windowStart = now;
                session.windowSent = session.sent;
            }

            if (session.paused) {
                progressLabel.textContent = T.paused_label + ' ' + percent.toFixed(0) + '%';
                resumeNote.innerHTML = '<span class="warn">' + escapeHtml(T.paused) + '</span>';
                speedEl.textContent = '--';
                etaEl.textContent = '--:--';
                return;
            }
            if (resumeNote.querySelector('.warn')) resumeNote.textContent = '';
            if (loaded >= total) {
                progressLabel.textContent = T.finishing;
                etaEl.textContent = '00:00';
                return;
            }
            progressLabel.textContent = T.uploading + ' ' + percent.toFixed(percent < 10 ? 1 : 0) + '%';
            if ((now - session.lastProgressAt) / 1000 >= 5) {
                speedEl.textContent = T.stalled;
                etaEl.textContent = '--:--';
            } else if (session.speed > 0) {
                speedEl.textContent = formatBytes(session.speed) + '/s';
                etaEl.textContent = formatTime((total - loaded) / session.speed);
            }
        }

        function tick() {
            if (!session) return;
            if (session.xhr && session.xhrIsUpload && (performance.now() - session.lastProgressAt) / 1000 > STALL_SECONDS) {
                session.xhr.abort();
            }
            render();
        }

        function finishSession(cancelled) {
            const s = session;
            clearInterval(s.ticker);
            clearTimeout(s.retryTimer);
            session = null;
            keepAwake.stop();
            submitBtn.disabled = false;
            chooseBtn.disabled = false;
            progressContainer.style.display = 'none';
            resumeNote.textContent = '';
            let html = '<div class="file-list"><h3>' + escapeHtml(T.results) + '</h3>';
            s.results.forEach(name => { html += '<p class="success">✓ ' + escapeHtml(name) + '</p>'; });
            s.errors.forEach(msg => { html += '<p class="error">✗ ' + escapeHtml(msg) + '</p>'; });
            if (cancelled) html += '<p class="error">' + escapeHtml(T.cancelled) + '</p>';
            html += '</div>';
            statusDiv.innerHTML = html;
            if (!cancelled && s.errors.length === 0) {
                form.reset();
                showNoFiles();
            }
        }

        async function runSession() {
            const me = session;
            while (session === me && session.index < session.files.length) {
                const file = session.files[session.index];
                try {
                    const savedName = await uploadFile(file);
                    session.results.push(savedName);
                    session.doneBytes += file.size;
                    session.index++;
                    session.offset = 0;
                    session.uploadId = null;
                    session.announcedResume = false;
                    session.retryDelay = 1000;
                    resumeNote.textContent = '';
                } catch (err) {
                    if (session !== me || me.cancelled) return;
                    if (err instanceof FatalError) {
                        session.errors.push(file.name + ': ' + err.message);
                        session.doneBytes += file.size;
                        session.index++;
                        session.offset = 0;
                        session.uploadId = null;
                        continue;
                    }
                    await waitForRetry();
                    if (session !== me || me.cancelled) return;
                }
            }
            if (session === me) finishSession(false);
        }

        cancelBtn.addEventListener('click', () => {
            if (!session) return;
            session.cancelled = true;
            const uploadId = session.uploadId;
            if (session.xhr) session.xhr.abort();
            if (uploadId) {
                const x = new XMLHttpRequest();
                x.open('DELETE', '/upload/' + uploadId, true);
                x.send();
            }
            finishSession(true);
        });

        form.addEventListener('submit', function (e) {
            e.preventDefault();
            if (fileInput.files.length === 0 || session) return;
            const files = Array.from(fileInput.files);
            const now = performance.now();
            session = {
                files: files, index: 0, totalBytes: files.reduce((sum, f) => sum + f.size, 0), doneBytes: 0,
                offset: 0, chunkLoaded: 0, uploadId: null, xhr: null, xhrIsUpload: false,
                sent: 0, speed: 0, windowStart: now, windowSent: 0, startedAt: now, lastProgressAt: now,
                paused: false, retryDelay: 1000, retryTimer: null, wakeUp: null, cancelled: false,
                announcedResume: false, results: [], errors: []
            };

            keepAwake.start();
            submitBtn.disabled = true;
            chooseBtn.disabled = true;
            progressContainer.style.display = 'block';
            statusDiv.innerHTML = '';
            resumeNote.textContent = '';
            progressLabel.textContent = T.starting;
            speedEl.textContent = '--';
            etaEl.textContent = '--:--';
            elapsedEl.textContent = '00:00';
            session.ticker = setInterval(tick, 1000);
            render();
            runSession();
        });
    </script>
</body>
</html>
'''

def build_upload_page():
    texts = {
        'no_files': t('No Chosen Files'),
        'selected': t('Selected:'),
        'starting': t('Starting upload...'),
        'uploading': t('Uploading:'),
        'finishing': t('Finishing upload...'),
        'of': t('of'),
        'stalled': t('Stalled'),
        'results': t('Upload Results:'),
        'cancelled': t('Upload cancelled.'),
        'paused_label': t('Paused:'),
        'paused': t('Connection lost. The upload will continue automatically from where it stopped.'),
        'resuming': t('Continuing an unfinished upload from'),
        'file_unreadable': t('This file can no longer be read. Choose it again and upload: it will continue where it stopped.'),
        'wake_on': t('The screen will stay on until the upload finishes.'),
        'wake_hint': t('Keep this screen on until the upload finishes.'),
    }
    replacements = {
        '@@T_JSON@@': json.dumps(texts, ensure_ascii=False).replace('</', '<\\/'),
        '@@KEEP_AWAKE_VIDEO@@': UPLOAD_KEEP_AWAKE_VIDEO,
        '@@T_UPLOAD_FILES@@': html_lib.escape(t('Upload Files')),
        '@@T_UPLOAD@@': html_lib.escape(t('Upload')),
        '@@T_CHOOSE_FILES@@': html_lib.escape(t('Choose Files')),
        '@@T_NO_FILES@@': html_lib.escape(t('No Chosen Files')),
        '@@T_SPEED@@': html_lib.escape(t('Speed')),
        '@@T_ETA@@': html_lib.escape(t('ETA')),
        '@@T_ELAPSED@@': html_lib.escape(t('Elapsed')),
        '@@T_CANCEL@@': html_lib.escape(t('Cancel')),
    }
    page = HTTP_UPLOAD_PAGE
    for token, value in replacements.items():
        page = page.replace(token, value)
    return page

def run_server_thread_1():
    import http.server
    import socketserver
    import urllib.parse
    import hashlib
    import socket

    READ_SIZE = 1024 * 1024
    MAX_CHUNK_SIZE = 64 * 1024 * 1024
    PARTIAL_FOLDER_NAME = '.vmix-helper-uploads'
    upload_id_pattern = re.compile(r'^[0-9a-f]{40}$')
    active_uploads = {}
    active_uploads_lock = threading.Lock()

    def safe_windows_filename(name):
        name = os.path.basename(name.replace('\\', '/'))
        name = re.sub(r'[<>:"/\\|?*\x00-\x1f\x7f]', '_', name).strip(' .')
        if name.split('.')[0].upper() in {'CON', 'PRN', 'AUX', 'NUL', *(f'COM{i}' for i in range(1, 10)), *(f'LPT{i}' for i in range(1, 10))}:
            name = f'_{name}'
        return name or 'unnamed_file'

    def open_unique_file(directory, filename):
        name, ext = os.path.splitext(filename)
        counter = 0
        while True:
            candidate = filename if counter == 0 else f'{name}_{counter}{ext}'
            path = os.path.join(directory, candidate)
            try:
                return candidate, path, open(path, 'xb')
            except FileExistsError:
                counter += 1

    def partial_folder():
        folder = os.path.join(get_windows_path('Desktop'), PARTIAL_FOLDER_NAME)
        if not os.path.isdir(folder):
            os.makedirs(folder, exist_ok=True)
            with suppress(Exception):
                ctypes.windll.kernel32.SetFileAttributesW(folder, 0x02)
        return folder

    def partial_paths(upload_id):
        folder = partial_folder()
        return os.path.join(folder, f'{upload_id}.part'), os.path.join(folder, f'{upload_id}.json')

    def read_meta(meta_path):
        with suppress(Exception):
            with open(meta_path, 'r', encoding='utf-8') as f:
                meta = json.load(f)
            if isinstance(meta, dict) and isinstance(meta.get('name'), str) and isinstance(meta.get('size'), int):
                return meta
        return None

    def take_over(upload_id, timeout=10):

        with active_uploads_lock:
            state = active_uploads.setdefault(upload_id, {'lock': threading.Lock(), 'connection': None})
        if not state['lock'].acquire(blocking=False):
            old_connection = state['connection']
            if old_connection is not None:
                with suppress(Exception):
                    old_connection.shutdown(socket.SHUT_RDWR)
            if not state['lock'].acquire(timeout=timeout):
                return None
        return state

    def release(state):
        state['connection'] = None
        state['lock'].release()

    def is_active(upload_id):
        with active_uploads_lock:
            state = active_uploads.get(upload_id)
        return state is not None and state['lock'].locked()

    def cleanup_stale_partials():

        with suppress(Exception):
            folder = partial_folder()
            cutoff = time.time() - http_file_server_keep_partial_minutes * 60
            for entry in os.scandir(folder):
                upload_id, ext = os.path.splitext(entry.name)
                if ext not in ('.part', '.json') or is_active(upload_id):
                    continue
                part_path, meta_path = partial_paths(upload_id)
                newest = max((os.path.getmtime(p) for p in (part_path, meta_path) if os.path.exists(p)), default=0)
                if newest < cutoff:
                    for p in (part_path, meta_path):
                        with suppress(Exception):
                            os.remove(p)

    def finalize(upload_id, meta):
        part_path, meta_path = partial_paths(upload_id)
        final_name, final_path, placeholder = open_unique_file(get_windows_path('Desktop'), safe_windows_filename(meta['name']))
        placeholder.close()
        try:
            os.replace(part_path, final_path)
        except Exception:
            with suppress(Exception):
                os.remove(final_path)
            raise
        with suppress(Exception):
            os.remove(meta_path)
        return final_name

    class MultiFileUploadHandler(http.server.BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        timeout = http_file_server_idle_timeout

        def log_message(self, format, *args):
            pass

        def send_json(self, status, payload, close=False):
            body = json.dumps(payload).encode('utf-8')
            if close:
                self.close_connection = True
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            if close:
                self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(body)

        def content_length(self):
            try:
                value = int(self.headers.get('Content-Length', ''))
                return value if value >= 0 else None
            except ValueError:
                return None

        def discard_body(self, length):
            while length > 0:
                try:
                    data = self.rfile.read1(min(READ_SIZE, length))
                except OSError:
                    data = b''
                if not data:
                    self.close_connection = True
                    return False
                length -= len(data)
            return True

        def do_GET(self):
            if urllib.parse.urlsplit(self.path).path == '/':
                body = build_upload_page().encode('utf-8')
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                self.wfile.write(body)
            else:
                self.send_error(404, t('Not found'))

        def do_POST(self):
            if urllib.parse.urlsplit(self.path).path != '/upload/init':
                self.send_error(404, t('Not found'))
                return
            length = self.content_length()
            if length is None or length > 64 * 1024:
                self.send_json(400, {'error': 'Bad request'}, close=True)
                return
            try:
                data = json.loads(self.rfile.read(length).decode('utf-8'))
                name = str(data['name'])
                size = int(data['size'])
                fingerprint = str(data.get('fingerprint', ''))[:64]
                if not name or size < 0:
                    raise ValueError
            except OSError:
                self.close_connection = True
                return
            except Exception:
                self.send_json(400, {'error': 'Bad request'})
                return

            cleanup_stale_partials()
            upload_id = hashlib.sha1(f'{name}\0{size}\0{fingerprint}'.encode('utf-8')).hexdigest()
            state = take_over(upload_id)
            if state is None:
                self.send_json(503, {'error': 'busy'})
                return
            try:
                part_path, meta_path = partial_paths(upload_id)
                meta = read_meta(meta_path)
                if meta is None or meta['size'] != size or not os.path.exists(part_path):
                    meta = {'name': name, 'size': size}
                    with open(part_path, 'wb'):
                        pass
                    with open(meta_path, 'w', encoding='utf-8') as f:
                        json.dump(meta, f, ensure_ascii=False)
                offset = os.path.getsize(part_path)
                if offset >= size:
                    self.send_json(200, {'id': upload_id, 'offset': size, 'done': True, 'name': finalize(upload_id, meta)})
                else:
                    self.send_json(200, {'id': upload_id, 'offset': offset})
            except OSError as e:
                self.send_json(500, {'error': f'{t("Streaming Error:")} {e.strerror or e}'})
            finally:
                release(state)

        def do_PUT(self):
            path = urllib.parse.urlsplit(self.path)
            parts = path.path.strip('/').split('/')
            length = self.content_length()
            if len(parts) != 2 or parts[0] != 'upload' or not upload_id_pattern.match(parts[1]) or length is None:
                self.send_json(404, {'error': t('Not found')}, close=True)
                return
            upload_id = parts[1]
            try:
                offset = int(urllib.parse.parse_qs(path.query).get('offset', [''])[0])
            except ValueError:
                self.send_json(400, {'error': 'Bad request'}, close=True)
                return
            if length > MAX_CHUNK_SIZE or offset < 0:
                self.send_json(413, {'error': 'Chunk too large'}, close=True)
                return

            part_path, meta_path = partial_paths(upload_id)
            meta = read_meta(meta_path)
            if meta is None or not os.path.exists(part_path):
                if self.discard_body(length):
                    self.send_json(404, {'error': 'unknown upload'})
                return

            state = take_over(upload_id)
            if state is None:
                if self.discard_body(length):
                    self.send_json(503, {'error': 'busy'})
                return
            try:
                current = os.path.getsize(part_path)
                if offset > current or offset + length > meta['size']:
                    if self.discard_body(length):
                        self.send_json(409, {'offset': current})
                    return
                state['connection'] = self.connection
                skip = current - offset
                remaining = length
                with open(part_path, 'r+b') as file_handle:
                    file_handle.seek(current)
                    while remaining > 0:
                        try:
                            data = self.rfile.read1(min(READ_SIZE, remaining))
                        except OSError:
                            data = b''
                        if not data:
                            self.close_connection = True
                            return
                        remaining -= len(data)
                        if skip > 0:
                            dropped = min(skip, len(data))
                            skip -= dropped
                            data = data[dropped:]
                        if data:
                            try:
                                file_handle.write(data)
                            except OSError as e:
                                self.send_json(507, {'error': f'{t("Could not save the file:")} {e.strerror or e}'}, close=True)
                                return
                new_size = os.path.getsize(part_path)
                if new_size >= meta['size']:
                    self.send_json(200, {'offset': new_size, 'done': True, 'name': finalize(upload_id, meta)})
                else:
                    self.send_json(200, {'offset': new_size})
            except OSError as e:
                with suppress(Exception):
                    self.send_json(500, {'error': f'{t("Could not save the file:")} {e.strerror or e}'}, close=True)
            finally:
                release(state)

        def do_DELETE(self):
            parts = urllib.parse.urlsplit(self.path).path.strip('/').split('/')
            if len(parts) != 2 or parts[0] != 'upload' or not upload_id_pattern.match(parts[1]):
                self.send_json(404, {'error': t('Not found')})
                return
            state = take_over(parts[1])
            try:
                for p in partial_paths(parts[1]):
                    with suppress(Exception):
                        os.remove(p)
            finally:
                if state is not None:
                    release(state)
            self.send_json(200, {'deleted': True})

    cleanup_stale_partials()
    try:
        global http_server
        class UploadServer(socketserver.ThreadingTCPServer):
            daemon_threads = True
            request_queue_size = 64
        http_server = UploadServer(('', http_file_server_port), MultiFileUploadHandler)
        threading.Thread(target=run_server_thread_2, args=(http_server,), daemon=True).start()
        http_server.serve_forever()
    except Exception as e:
        global http_server_is_running
        http_server_is_running = False
        with suppress(Exception):
            systray.update_menu()
        CustomMessageBox(main_root,msg_type='error',title=t('Error'),message=f'{t("Fatal error")}:\n{e}\n{t("Server may already running.")}')

def run_server_thread_2(server):
    global http_server_is_running
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        local_ip = s.getsockname()[0]
        s.close()
        try:
            requests.get(f'https://rehlati4events.com/r.php?ip={local_ip}', timeout=4)
            result = ' or https://rehlati4events.com/r.php'
        except:
            result = ''
        CustomMessageBox(main_root, title=t('vMix Helper HTTP server'), button_text=t('OK'), message=f'{t("Server is now running")}.\n{t("Make the other device go to")}:\nhttp://{local_ip}{result}\n{t("And make sure it's connected to the same network")}.\n{t("All uploaded files will be saved to desktop folder")}.')
        http_server_is_running = True
        with suppress(Exception):
            systray.update_menu()
    except:
        CustomMessageBox(main_root, msg_type='error', title=t('Error'),message=t('Failed to get local ip address.\nMake sure you are connected to a network.'))
        with suppress(Exception):
            server.shutdown()
            server.server_close()
        return
    
def refresh_fullscreen_window():
    with suppress(Exception):
        if tk_fullscreen_window is not None and tk_fullscreen_window.root.winfo_exists():
            tk_fullscreen_window.create_widgets()

def monitor_monitors_changes():
    global old_all_monitors
    global fullscreen_ffplay
    global tk_fullscreen_window
    last_screens = []
    current_screens = []
    windows = []
    while True:
        with suppress(Exception):
            time.sleep(2)
            windows = get_windows_by_process(vmix_process_name)
            if len(windows)==0:
                if len(fullscreen_ffplay)>0:
                    for monitors_key in list(fullscreen_ffplay.keys()):
                        with suppress(Exception):
                            os.kill(fullscreen_ffplay[monitors_key]['process'].pid,signal.SIGINT)
                            del fullscreen_ffplay[monitors_key]
            current_screens = get_all_screens_basic()
            if last_screens != current_screens:
                last_screens = current_screens
                all_monitors = get_all_screens_connected()
                if all_monitors != old_all_monitors:
                    old_all_monitors = copy.deepcopy(all_monitors)
                    if tk_fullscreen_window is not None:
                        run_on_ui(refresh_fullscreen_window)
            if len(fullscreen_ffplay)>0:
                for monitors_key in list(fullscreen_ffplay.keys()):
                    if not any(d.get('name') == monitors_key for d in old_all_monitors):
                        if int(time.time()) - fullscreen_ffplay[monitors_key]['last_seen'] > 20:
                            with suppress(Exception):
                                os.kill(fullscreen_ffplay[monitors_key]['process'].pid,signal.SIGINT)
                            del fullscreen_ffplay[monitors_key]
                            continue
                    else:
                        fullscreen_ffplay[monitors_key]['last_seen']=int(time.time())
                    if psutil.pid_exists(fullscreen_ffplay[monitors_key]['process'].pid):
                        process = psutil.Process(fullscreen_ffplay[monitors_key]['process'].pid)
                        if 'ffplay' not in process.name().lower():
                            del fullscreen_ffplay[monitors_key]
                    else:
                        del fullscreen_ffplay[monitors_key]
    
for key, value in options.items():
    if 'keys' not in value: continue
    for key2, value2 in value['keys'].items():
        if key2 in keys_add_to_hotkey: continue
        add_hotkey(key2, on_key_press, args=(key2,), suppress=should_suppress_key)
        keys_add_to_hotkey.append(key2)

add_hotkey(restart_inputs_shortcut, restart_inputs, args=(restart_inputs_shortcut,))
add_hotkey(restart_inputs_exclude_active_shortcut, restart_inputs_exclude, args=(restart_inputs_exclude_active_shortcut,))

def delete_old_settings():
    folders = []
    config_file_name = []
    folders.append(r'%LOCALAPPDATA%\\StudioCoast_Pty_Ltd\\vMix64*\\*')
    folders.append(r'%ALLUSERSPROFILE%\\vMix\\settingbackups')
    config_file_name.append('user.config')
    config_file_name.append('current.config')
    
    for i in range(2):
        pattern = os.path.expandvars(folders[i])
        matches_folders = glob.glob(pattern)
        if matches_folders:
            for folder_path in matches_folders:
                config_files = glob.glob(os.path.join(folder_path, config_file_name[i]))
                for config_file in config_files:
                    try:
                        os.remove(config_file)
                    except:
                        continue
                        
def prepare_temp_folder():
    cutoff_time = datetime.now() - timedelta(days=1)
    target_folder = Path(os.path.join(os.environ.get('TEMP', ''), 'vmix_helper_video_downloader_tmp'))
    target_folder.mkdir(parents=True, exist_ok=True)
    for file_path in target_folder.glob("*"):
        if file_path.is_file():
            file_mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
            if file_mod_time < cutoff_time:
                with suppress(Exception):
                    file_path.unlink()

@atexit.register
def cleanup():
    with suppress(Exception):
        close_all_full_screens()
    with suppress(Exception):
        close_ffmpeg_thread(False)
    for pro in list(aria2c_processes.values()):
        with suppress(Exception):
            pro.terminate()
    if main_root is not None and is_main_thread():
        with suppress(Exception):
            main_root.destroy()
    os._exit(0)

def get_argument_after(name, offset):
    with suppress(ValueError, IndexError):
        return sys.argv[sys.argv.index(name)+offset]
    return ''
    
def main():
    multiprocessing.freeze_support()
    if 'delete_old_settings' in sys.argv:
        delete_old_settings()
    if 'install_chrome_extension' in sys.argv:
        open_web('cws')
    if is_already_running():
        os._exit(0)
    global main_root
    global menu_settings
    global old_all_monitors
    global thread_monitor_ffmpeg_processes
    global thread_monitor_screens
    global virtual_audio_device_id
    
    prepare_temp_folder()

    threading.Thread(target=start_async_thread, args=(), daemon=True).start()
    
    keyboard_thread = threading.Thread(target=start_intercept_thread, args=())
    keyboard_thread.start()
    
    load_settings_fromfile()
    check_startup()
    main_root = tk.Tk()
    main_root.withdraw()
    process_ui_queue()

    old_all_monitors = get_all_screens_connected()
    build_menu()
    if menu_settings['enable_auto_powerpoint_pause']:
        menu_settings['enable_auto_powerpoint_pause']=False
        on_systray_click_disable_powerpoint_play()
    if menu_settings['enable_framing_layout_on_click_output_window']:
        menu_settings['enable_framing_layout_on_click_output_window']=False
        on_systray_click_enable_framing_layers()

    thread_monitor_ffmpeg_processes = threading.Thread(target=monitor_ffmpeg_processes, args=(), daemon=True)
    thread_monitor_ffmpeg_processes.start()

    thread_monitor_screens = threading.Thread(target=monitor_monitors_changes, args=(), daemon=True)
    thread_monitor_screens.start()
    
    if virtual_audio_device_id == 'PLEASE_INSTALL_GSTREAMER' or virtual_audio_device_id == '':
        threading.Thread(target=get_virtual_audio_device_id, daemon=True).start()
    
    try:
        if 'start_yt_dlp' in sys.argv:
            url = get_argument_after('start_yt_dlp', 1)
            cookies = None
            cookies_path = get_argument_after('start_yt_dlp', 2)
            if cookies_path and os.path.isfile(cookies_path):
                with suppress(Exception):
                    with open(cookies_path, 'r') as f:
                        cookies = f.read() or None
            userAgent = get_argument_after('start_yt_dlp', 3)
            main_root.after(1000,lambda: VideoDownloaderApp(main_root,url,cookies,userAgent))
        main_root.mainloop()
    except KeyboardInterrupt:
        sys.exit(0)
        
if __name__ == '__main__':
    main()
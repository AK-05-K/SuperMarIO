import cv2
import mediapipe as mp
from custom_input_task import custom_input_loop
from game_files.Anonymization import displayAnonymization

showBodyMarkers = True  # Set to False to not display the body markers. This might save some performance.
showAnonymization = True  # Set to True to be obfuscated in your submission

mp_pose = None
pose = None
mp_drawing = None
playerFrame = None

def custom_input_thread(stop_event):
    global pose, mp_pose, mp_drawing #Programm damit sagen, das ich auf die globalen Variablen zugreifen möchte
    mp_pose = mp.solutions.pose #das körpertracking-tool von mediapipe (erkennt bis zu 33 Körperpunkte (landmarks))
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) #konfidenzschwellen
    mp_drawing = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(0) #öffnen der webcam

    while not stop_event.is_set(): #solange stop_event nicht gesetzt ist (zb spiel läuft) bleibt schleife aktiv, verarbeitet live jedes kamerabid
        ret, frame = cap.read() #solange ret true ist wird in frame das aktuelle bild von der webcam gespeichert
        if not ret:
            break

        #frame = cv2.flip(frame, 1)  # Spiegeln damit rechte bewegungen auch rechts sind und für links genauso
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) #konvertieren von BGR zu RGB weil Mediapipe RGB akzeptiert

        updated_frame, markerList = getMarkerListAndShowMarkers(frame_rgb, showBodyMarkers)
        #updated_frame gibt das bild mit eingezeichneten markern zurück und markerList eine Liste der erkannten Markern (koordinaten, strukturen etc..)

        if markerList is not None: #überpüft ob überhaupt marker erkannt wurden
            custom_input_loop(markerList)#wenn marker erkennt werden wird die methode aus der custom_input_task klasse mit den markern aufgerufen

        displayWebcam(updated_frame, markerList)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def getMarkerListAndShowMarkers(frame, showBodyMarkers):
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) #bild in RGB umwandeln (Mediapipe erwartet RGB)

    #pose-Landmarks analysieren
    results = pose.process(frame_rgb) #process analysiert das bild und erkennt einzelne gelenkpunkte

    #wenn Landmarks gefunden wurden:
    if results.pose_landmarks: #ist none wenn kein körper gefunden wurde, wenn einer gefunden wurde, dann in einer liste von 33 punkten )kopf,fuß,schultern..)
        if showBodyMarkers: #schalter (true/false) ob marker im bild gezeichnet werden sollen (wurde ganz oben im code intialisiert)
            mp_drawing.draw_landmarks( #draw_landmarks zeichnet punkte, linien
                frame,                      #der aktuelle frame auf dem gezeichnet wird
                results.pose_landmarks,     #die erkannten gelenkpunkte
                mp_pose.POSE_CONNECTIONS    #verbindet punkte
            )
        return frame, results.pose_landmarks  # frame -> gibt das bearbeitete bild mit eingezeichneten markern zurück / results.pose_landmarks -> NormalizedLandmarkList
    else:
        return frame, None


## This method should not be changed.
def displayWebcam(frame, markerList):
    if showAnonymization:
        frame = displayAnonymization(frame, markerList)
    mirrored_frame = cv2.flip(frame, 1)
    # cv2.imshow('Webcam Feed', mirrored_frame)
    mirrored_frame = cv2.resize(mirrored_frame, (280, 213))
    mirrored_frame = cv2.cvtColor(mirrored_frame, cv2.COLOR_BGR2RGB)
    global playerFrame
    playerFrame = mirrored_frame

## This method should not be changed.
def getPlayerFrame():
    return playerFrame
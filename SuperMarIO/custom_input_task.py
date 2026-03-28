from game_files.custom_actions import post_action, Action

#zustände speichern, um ständiges Wiederholen zu vermeiden
prev_left = False
prev_right = False
prev_jump = False
prev_shoot = False

def custom_input_loop(markerList):
    global prev_left, prev_right, prev_jump

    if markerList is None:
        return

    landmarks = markerList.landmark

    #koordinaten in variablen speichern um den zugriff auf die koordinaten zu vereinfachen
    left_foot = landmarks[31]
    right_foot = landmarks[32]
    left_hand = landmarks[15] #es gibt nicht die möglichkeite linke hand auszuwählen, deswegen linkes handgelenk
    right_hand = landmarks[16] #dasselbe wie linke hand nur für rechts
    left_shoulder = landmarks[11]
    right_shoulder = landmarks[12]
    left_knee = landmarks[25]
    right_knee = landmarks[26]
    right_index = landmarks[20]




    #lauf-Logik: nach LINKS (linker Fuß links links von der linken hand)
    if left_foot.x > left_hand.x:
        if not prev_left:
            post_action(Action.LEFT)
            prev_left = True
    else:
        if prev_left:
            post_action(Action.LEFT_STOP)
            prev_left = False

    #lauf-Logik: nach RECHTS (rechter Fuß rechts von der rechten hand)
    if right_foot.x < right_hand.x:
        if not prev_right:
            post_action(Action.RIGHT)
            prev_right = True
    else:
        if prev_right:
            post_action(Action.RIGHT_STOP)
            prev_right = False

    #sprung-Logik: beide Hände oben im Bild (beide hände über beiden schultern)
    if left_hand.y < left_shoulder.y and right_hand.y < right_shoulder.y:
        if not prev_jump:
            post_action(Action.JUMP)
            prev_jump = True
    else:
        if prev_jump:
            post_action(Action.JUMP_STOP)
            prev_jump = False

    #komplett stehenbleiben
    if left_hand.y > left_knee.y and right_hand.y > right_knee.y:
            post_action(Action.RIGHT_STOP)
            post_action(Action.LEFT_STOP)

    #schießen
    #if right_hand.x > right_foot.x and left_hand.x > left_foot.x:
    #    if not prev_shoot:
    #       post_action(Action.SHOOT)
    #else:
    #    if prev_shoot:
    #        post_action(Action.SHOOT_STOP)
    #entweder habe ich es nicht hinbekommen oder es gibt keine shoot funktion


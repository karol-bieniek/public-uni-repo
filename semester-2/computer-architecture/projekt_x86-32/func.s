    section .text
    global shadeexceptring

shadeexceptring:
    push ebp
    mov ebp, esp

    sub esp, 12  ; zmiennne lokalne

    push ebx
    push esi
    push edi
; --------------------------------------------

    ; Przygotowanie zmiennej lokalnej: dark = [(100 - perc)*256 ] / 100 | mnożenie prze z 256 aby pracować na liczbach a nie ułamkack
    xor edx, edx
    mov eax, 100
    mov ebx, eax        ; ebx = 100 -> dzielnik


    sub eax, [ebp+36]   ; eax = 100 - perc
    sal eax, 8          ; eax = (100 - perc) * 256
    div ebx            ; eax = dark = [(100 - perc) * 256 ] / 100 | eax - dzielna | ebx - dzielnik | wynik w eax

    mov [ebp-4], eax    ; zapisujemy eax(dark) jako zmienną lokalną

    ; Zmienna lokalna - r^2
    mov eax, [ebp+28]
    imul eax, eax
    mov [ebp-8], eax    ; [ebp-8] --> r*r

    ; Zmienna (w+r)^2
    mov eax, [ebp+28]
    add eax, [ebp+32]
    imul eax, eax
    mov [ebp-12], eax ; [ebp-12] --> (w+r)^2

;--------------------------------------

    ; Inicjalizacja
    mov eax, [ebp+8]    ; eax = img  -- wskaźnik na piksel
    mov ecx, [ebp+12]   ; ecx = width
    mov edx, [ebp+16]   ; edx = height
    mov ebx, [ebp+20]   ; ebx = x
    mov esi, [ebp+24]   ; esi = y
    mov edi, [ebp+40]   ; edi = stride



;-------------------------------------------






next_row:               ; tyle ile jest wyskokości
    mov ecx, [ebp+12]   ; przywracamy długość
    mov edi, [ebp+40]   ; przywracamy stride

process_pixel:          ; tyle ile jest szerokości z uwzględnieneim stride

    ; Zapisujemy wartości
    push ecx         ; do modyfikacji koloru
    push edx         ; tu wczytamy zmnienną lokalną ze stosu -> dark

    ; Sprawdzamy czy dany pixel leży w naszym pierscieniu -> z równania okręgu
    ; ebx = px, esi = py
    ; 1) zamieniamy offset z eax na współrzędne (x,y)

    mov edx, eax        ; edx = aktualny offset
    push eax            ; bo chcemy dzielenić

    mov eax, edx        ; eax = offset
    xor edx, edx        ; dla dzielenia

    sub eax, [ebp+8]    ; offset = offset - początek | eax -> dzielna
    mov ecx, eax        ; zapisujemu ten offet
    mov ebx, edi        ; ebx -> dzielnik -> stride
    div ebx             ; eax (py) = eax / ebx  | rem = edx to reszta z dzielenia
    mov esi, eax        ; esi to Y aktualnie przerabaianego pixela


    mov eax, edx            ; rem = edx = eax -> nowa dzielna
    mov ebx, 3              ; nowy dzielnik
    xor edx, edx            ; wyzerowanie edx dla dzielenia
    div ebx                 ; eax (px) = eax / 3
    mov ebx, eax            ; ebx to X aktualnie przerabianego piksela

    pop eax

    ; 2) Sprawdzamy czy ten piksel leży w pierścieniu: ebx = px, esi = py
    mov ecx, ebx        ; ecx = xp
    sub ecx, [ebp+20]   ; ecx = xp - x0   ; x0 - środek okręgu
    imul ecx, ecx       ; ecx = (xp-x0)^2

    mov edx, esi        ; edx = yp
    sub edx, [ebp+24]   ; edx = yp - y0
    imul edx, edx       ; (yp - y0)^2

    add edx, ecx        ; edx = (xp - x0)^2 + (yp - y0)^2

    cmp [ebp-12], edx
    jb  darken
    cmp [ebp-8], edx
    jb skip_darken

    ; PRZYCIEMNIANIE
    ; Eax skazyje na dany piksel czyli 1 z 3B
    ; Wzór: Nowa_wartość = Stara_wartość * [ (100-perc)*256 / 100 ] / 256  --> ecx = ecx * dark(edx) / 256

darken:
    mov edx, [ebp-4] ; edx = dark

    ; Przyciemnienie 1 piksela - Blue
    movzx ecx, byte [eax]      ; wartość koloru
    imul ecx, edx              ; nowa wartość
    sar ecx, 8                 ; powrót na poprawną skale
    mov  [eax], cl             ; B - przyceimbinie

    ; Przyciemnienie 2 piksela - Green
    movzx ecx, byte [eax+1]
    imul ecx, edx
    shr ecx, 8
    mov [eax+1], cl

    ; Przyciemnienie
    movzx ecx, byte [eax+2]
    imul ecx, edx
    shr ecx, 8
    mov [eax+2], cl

skip_darken:
    ; Przywrócenie zapisanych wartości
    pop edx
    pop ecx
    ; KOONIEC operacji przyciemniania

    add eax, 3              ; 1 pixel tp 3 bajty
    dec ecx
    jnz process_pixel      ; jeśli ecx != 0 skocz
        ; ecx = 0
    mov ecx, [ebp+12]       ; ecx = width
    lea ecx, [ecx*2 + ecx]  ; ecx = 3*width --> długość wiersza w bajtach bez wyrównania
    sub edi, ecx            ; sprawdzamy ile pikseli jest 'pustych' ze stride
    add eax, edi            ; przesuwamy wskaźnik o te puste piksele -> omijamy je

    dec edx                 ; odejmujemy od wysokości 1 bo przerobiliśmy ten wiersz
    jnz next_row            ; skaczemy do next_row jeśli edx jest 0 -> czyli przerobiliśmy wszystkie wiersze



;--------------------------------------
end:
    xor eax, eax
    pop edi
    pop esi
    pop ebx

    mov esp, ebp
    pop ebp
    ret


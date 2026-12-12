    section .text
    global shadeexceptring

shadeexceptring:
    push rbp
    mov rbp, rsp


    sub rsp, 16

    push r12
    push r13
    push r14
    push r15
    push rbx
; --------------------------------------------


    ; Inicjalizacja
    ; rdi - img
    ; rsi - width
    ; rdx - height
    ; rcx - x
    ; r8 -- y
    ; r9 -- r
    ; [rbp+16] - w
    ; [rbp+24] - perc
    ; [rbp+32] - stride

; -------------------------------------------


    ; Przypisanie
    ; rdi - img
    ; rsi - width
    ; r13 - height
    ; rcx - x
    ; r8 -- y
    ; r9 -- r   ale tez r*r
    ; r10 - w   ale też (w+r)^2
    ; r11 - perc ale tez dark
    ; r12 - stride
    ; r14 - img - pierwszy adres (niezmienouny)

    ; rax - rejestr pomocniczy

    mov r10, [rbp+16]
    mov r11, [rbp+24]
    mov r12, [rbp+32]
    mov r13, rdx
    mov r14, rdi

    ; Zmienne lokalne
    mov [rbp-8], rcx
    mov [rbp-16], r8

    ; r15,     rbx -> wolne    ,   rdx - dzielenie

; -----------------------------------------------

    ; Zmienne pomocnicze:
    ; r11 - perc | dark
    ; r9 - r^2
    ; r10 = (w+r)^2

    ; Przygotowanie zmiennej lokalnej: dark = [(100 - perc)*256 ] / 100 | mnożenie prze z 256 aby pracować na liczbach a nie ułamkack
    ; rbx - dzielnik
    ; rax - dzielna oraz wynik
    ; rdx - reszta

    xor rdx, rdx
    mov rax, 100
    mov rbx, rax        ; rbx = 100 -> dzielnik


    sub rax, r11        ; rax = 100 - perc
    sal rax, 8          ; eax = (100 - perc) * 256
    div rbx             ; eax = dark = [(100 - perc) * 256 ] / 100 | rax - dzielna | rbx - dzielnik | wynik w rax

    mov r11, rax        ; zapisujemy rax(dark)  do r11


    ; Zmienna (w+r)^2 -> r10
    add r10, r9         ; r10 = w + r
    imul r10, r10       ; r10 = (w+r)^2


    ; Zmienna pomocnicza - r^2 -> r9
    imul r9, r9


; --------------------------------------

    ; Zawartości rejestrów
    ; rdi - img
    ; rsi - width
    ; r13 - height -> licznik 2 pętli
    ; [rbp-8] - x
    ; [rbp-16] - y
    ; r9 -- r*r
    ; r10 - (w+r)^2
    ; r11 - dark
    ; r12 - stride
    ; r14 - img (niezmienione)


    ; rax - rejestr pomocniczy
    ; rbx - rejestr pomocniczy
    ; r15 - rejestr pomocniczy oraz px

    ;
    ; rdx - wolny - reszta z dzielenia ????



    ; r8 - py
    ; rcx - licznik pętli (widht)





next_row:               ; tyle ile jest wyskokości
    mov rcx, rsi

process_pixel:          ; tyle ile jest szerokości z uwzględnieneim stride


    ; Sprawdzamy czy dany pixel leży w naszym pierscieniu -> z równania okręgu
    ; r15 = px, r8 = py


    ; 1) zamieniamy offset (rdi) z rax na współrzędne (x,y)

    mov rax, rdi        ; rax = offset
    xor edx, edx        ; dla dzielenia

    sub rax, r14        ; offset = offset - początek | rax -> dzielna
    mov r15, rax        ; zapisujemu ten offet-poczatek
    mov rbx, r12        ; rbx -> dzielnik -> stride
    div rbx             ; rax (py) = rax / rbx  | rem = edx to reszta z dzielenia
    mov r8, rax        ; r8 to Y aktualnie przerabaianego pixela


    mov rax, rdx            ; rem = rdx = rax -> nowa dzielna
    mov rbx, 3              ; nowy dzielnik
    xor rdx, rdx            ; wyzerowanie rdx dla dzielenia
    div rbx                 ; rax (px) = rax / 3
    mov r15, rax            ; ebx to X aktualnie przerabianego piksela


    ; 2) Sprawdzamy czy ten piksel leży w pierścieniu: r15 = px, r8 = py
    mov rax, r15        ; rax = xp
    sub rax, [rbp-8]    ; ecx = xp - x0   ; x0 - środek okręgu
    imul rax, rax       ; ecx = (xp-x0)^2

    mov rbx, r8         ; rbx = yp
    sub rbx, [rbp-16]   ; ebx = yp - y0
    imul rbx, rbx       ; (yp - y0)^2

    add rbx, rax        ; rbx = (xp - x0)^2 + (yp - y0)^2

    cmp r10, rbx
    jb  darken
    cmp r9, rbx
    jb skip_darken

    ; PRZYCIEMNIANIE
    ; rdi skazyje na dany piksel czyli 1 z 3B
    ; Wzór: Nowa_wartość = Stara_wartość * [ (100-perc)*256 / 100 ] / 256  --> rax = rax * dark(r11) / 256

darken:

    ; Przyciemnienie 1 piksela - Blue
    movzx rax, byte [rdi]      ; wartość koloru
    imul rax, r11              ; nowa wartość
    sar rax, 8                 ; powrót na poprawną skale
    mov  [rdi], al             ; B - przyceimbinie

    ; Przyciemnienie 2 piksela - Green
    movzx rax, byte [rdi+1]
    imul rax, r11
    shr rax, 8
    mov [rdi+1], al

    ; Przyciemnienie
    movzx rax, byte [rdi+2]
    imul rax, r11
    shr rax, 8
    mov [rdi+2], al

skip_darken:
    ; KOONIEC operacji przyciemniania

    add rdi, 3              ; 1 pixel tp 3 bajty
    dec rcx
    jnz process_pixel       ; jeśli rcx != 0 skocz
        ; ecx = 0
    mov rcx, rsi            ; ecx = width
    lea rcx, [rcx*2 + rcx]  ; ecx = 3*width --> długość wiersza w bajtach bez wyrównania

    mov rbx, r12            ; tymczaowy stride

    sub rbx, rcx            ; sprawdzamy ile pikseli jest 'pustych' ze stride
    add rdi, rbx            ; przesuwamy wskaźnik o te puste piksele -> omijamy je

    dec r13                 ; odejmujemy od wysokości 1 bo przerobiliśmy ten wiersz
    jnz next_row            ; skaczemy do next_row jeśli edx jest 0 -> czyli przerobiliśmy wszystkie wiersze



;--------------------------------------
end:
    xor rax, rax

    pop rbx
    pop r15
    pop r14
    pop r13
    pop r12

    mov rsp, rbp
    pop rbp
    ret


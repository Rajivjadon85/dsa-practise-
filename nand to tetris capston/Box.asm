// Box.asm
// Nand to Tetris - I (ETCCNT301) Capstone Project
// Student: Rajiv Jadon
// Roll No: 2501010174
// Personal Number K = 74
//
// Box Specifications for K = 74:
// - Start Row: K = 74
// - Screen Base Address: SCREEN + 32 * K = 16384 + 32 * 74 = 18752
// - Box Height: 20 rows (Row 74 to 93)
// - Box Width: 16 * ((K mod 4) + 1) = 16 * ((74 mod 4) + 1) = 16 * 3 = 48 pixels
//   48 pixels = 3 consecutive words (16 bits each) starting from left edge
//
// Functionality:
// - If any key is pressed (RAM[KBD] != 0), draws a black box (value = -1)
// - If no key is pressed (RAM[KBD] == 0), clears the box to white (value = 0)

(MAIN_LOOP)
    // 1. Check keyboard register (KBD = 24576)
    @KBD
    D=M
    @KEY_PRESSED
    D;JNE

(KEY_RELEASED)
    // No key is pressed -> set color = 0 (white)
    @color
    M=0
    @DRAW_BOX
    0;JMP

(KEY_PRESSED)
    // Key is pressed -> set color = -1 (black, all 16 bits set)
    @color
    M=-1

(DRAW_BOX)
    // Initialize starting row screen address:
    // SCREEN (16384) + 32 * K (2368) = 18752
    @18752
    D=A
    @addr
    M=D

    // Initialize row counter (20 rows)
    @20
    D=A
    @rows_left
    M=D                                                                                     

(ROW_LOOP)
    // If rows_left == 0, finished drawing the box -> return to MAIN_LOOP
    @rows_left
    D=M
    @MAIN_LOOP
    D;JEQ

    // Fill the 3 words of the current row (48 pixels total)
    @color
    D=M
    @addr
    A=M
    M=D        // Word 0 (pixels 0 to 15)
    A=A+1
    M=D        // Word 1 (pixels 16 to 31)
    A=A+1
    M=D        // Word 2 (pixels 32 to 47)

    // Advance addr to next row (each row is 32 words apart)
    @32
    D=A
    @addr
    M=D+M

    // Decrement rows_left counter
    @rows_left
    M=M-1

    // Repeat for next row
    @ROW_LOOP
    0;JMP

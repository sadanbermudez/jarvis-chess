# Commentary and extracted claims

Check that every claim below appears in the commentary above it, and that the commentary makes no checkable statement missing from the list.

## grounded · https://lichess.org/ZRLfDc2e · ply 28 · Black played Nxd5, engine best Nfd7

FEN before: `r1b1k2r/1pq1bp2/2pp1npp/p1nPp3/P1B1P2N/BPN4P/2P2PP1/R2QR1K1 b kq - 2 14`

> At move 14...Nxd5, Black blunders by capturing a pawn that was defended by the knight on c3, allowing 15. exd5 to open the e-file and create a passed d-pawn with a significant evaluation drop from +1.29 to +3.75. The engine's preferred move, 14...Nfd7, maintains a solid defensive structure, keeping the position within a manageable +1.29 evaluation after 15. Nf3 O-O 16. Qd2 Kg7 17. Rad1. By playing Nxd5, Black fails to address the tension on the d-file and allows White to seize a decisive spatial and material advantage.

- FALSE: `{"type": "hanging", "square": "d5", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Nfd7", "position": "before"}` (engine top 2: ['Nfd7', 'Qb6'])
- TRUE: `{"type": "loses_material", "square": "d5", "position": "after"}` (Black knight on d5: White wins 3 by capturing)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +5.57 for White)
- to label by hand: White's pawn on e4 defended the pawn on d5.
- to label by hand: Black's move 14...Nxd5 allowed White to play 15. exd5.
- to label by hand: The engine evaluation increased from +1.29 to +3.75 after 14...Nxd5.
- to label by hand: The best line 14...Nfd7 15. Nf3 O-O 16. Qd2 Kg7 17. Rad1 maintains an evaluation of +1.29.

## grounded · https://lichess.org/ZRLfDc2e · ply 34 · Black played Qd7, engine best Qd8

FEN before: `r1b1k2r/1pq2p2/2pP2pp/p1p1p3/P1B4b/1PN4P/2P2PP1/R2QR1K1 b kq - 0 17`

> 14...Qd7 is a mistake that allows 15. Rxe5+, exploiting the pin on the e5 pawn and the fact that the queen on d7 blocks the d-file defense. The engine’s preferred 14...Qd8 maintains the defense of the e5 square and keeps the queen active, preventing immediate tactical strikes. By playing Qd7, Black fails to address the hanging pieces and the tactical vulnerability of the e5 pawn, leading to a significant evaluation drop from +4.17 to +7.01.

- TRUE: `{"type": "best_move", "move": "Qd8", "position": "before"}` (engine top 2: ['Qd8', 'Qb6'])
- TRUE: `{"type": "hanging", "square": "e5", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "c7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "pinned", "square": "e5", "position": "before"}` (pinned to its own king)
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +5.79 for White)
- to label by hand: 14...Qd7 fails to defend the e5 pawn effectively against 15. Rxe5+.
- to label by hand: 14...Qd8 is the engine's best move, maintaining better defensive coordination.
- to label by hand: The move 14...Qd7 causes the evaluation to drop from +4.17 to +7.01.

## grounded · https://lichess.org/BcAhQn3U · ply 33 · White played Ba1, engine best Ne5

FEN before: `2rqr1k1/p4ppp/1pn2bb1/2pp4/3Pn1P1/1P2PN1P/PB1N1PB1/2RQR1K1 w - - 1 17`

Call error: HTTPError: HTTP Error 500: Internal Server Error

Parse problem: empty reply

> (empty)


## grounded · https://lichess.org/BcAhQn3U · ply 60 · Black played Bf3, engine best Rf8

FEN before: `2r1r1k1/p2R2p1/1p6/2p1p2b/4p2q/1P2P3/P2Q1PB1/1R3K2 b - - 1 30`

> By playing 30...Bf3, Black misses the best move 30...Rf8, which maintains a crushing -5.16 evaluation compared to the -1.21 resulting from the blunder. The engine's line 30...Rf8 31. Rb2 Bf3 32. Qd6 Qg4 33. Bxf3 demonstrates that Black’s bishop on f3 was not creating immediate threats that compensated for the loss of coordination. In the actual position before the move, Black had checks available including Be2+ and Qh1+, but Bf3 failed to capitalize on the hanging white rook on d7 or the exposed king. The move effectively resigned the winning advantage by allowing White to simplify into a manageable endgame.

- TRUE: `{"type": "best_move", "move": "Rf8", "position": "before"}` (engine top 2: ['Kh8', 'Rf8'])
- FALSE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- to label by hand: 30...Rf8 is the best move for Black, keeping the evaluation at -5.16.
- to label by hand: 30...Bf3 is a blunder that drops the evaluation to -1.21.
- to label by hand: The engine line 30...Rf8 31. Rb2 Bf3 32. Qd6 Qg4 33. Bxf3 shows White can exchange the active bishop.
- to label by hand: Before 30...Bf3, Black had checks available such as Be2+, Qxf2+, and Qh1+.
- to label by hand: Black is ahead by two pawns (material_white_minus_black: -2).

## grounded · https://lichess.org/BcAhQn3U · ply 63 · White played Qf7, engine best Bxf3

FEN before: `2r1r2k/p2R2p1/1p6/2pQp3/4p2q/1P2Pb2/P4PB1/1R3K2 w - - 4 32`

> The move 32. Qf7 is a blunder that ignores the tactical necessity of 32. Bxf3, which maintains a manageable evaluation of -1.10 compared to the catastrophic drop to -6.26 after the queen move. By playing Qf7, White fails to eliminate the strong black bishop on f3 and instead exposes the queen to immediate retaliation, allowing Black to respond with 32... Qg4. This sequence capitalizes on the weakened kingside structure and the undefended state of White's position, leading to a decisive material and positional advantage for Black.

- TRUE: `{"type": "best_move", "move": "Bxf3", "position": "before", "position_defaulted": true}` (engine top 2: ['Bxf3', 'Qd6'])
- FALSE: `{"type": "hanging", "square": "f3", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- to label by hand: 32. Qf7 allows 32... Qg4, exploiting the weakened kingside.
- to label by hand: The engine evaluation drops from -1.10 to -6.26 after 32. Qf7.
- to label by hand: White's queen on f7 is exposed to Black's queen on g4.

## grounded · https://lichess.org/BcAhQn3U · ply 70 · Black played Qxc4, engine best Qxd7

FEN before: `2r2r1k/p2R2p1/1p6/2p1p3/2Q3q1/1P2Pp2/P4P2/1R2K3 b - - 3 35`

> At move 35, Black’s `Qxc4` is a blunder that allows White to retain the strong rook on d7, whereas the engine’s preferred `Qxd7` wins the exchange and forces an immediate simplification via `36. Qh4+ Kg8 37. Rd1`. By capturing the queen instead of the rook, Black leaves the d7-rook hanging and misses a decisive material advantage, as indicated by the fact that `White rook on d7` is listed as a hanging piece in the pre-move position analysis. The engine evaluation confirms this error, showing a massive swing from `-8.73` to `-2.52` centipawns, reflecting the lost opportunity to convert the winning position.

- TRUE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Qxd7", "position": "before"}` (engine top 2: ['Qxd7', 'Qg1+'])
- to label by hand: White rook on d7 is a hanging piece in the position before Black's move.
- to label by hand: The engine line 36. Qh4+ Kg8 37. Rd1 follows the best move Qxd7.
- to label by hand: Capturing the rook on d7 wins the exchange for Black.
- to label by hand: The move Qxc4 allows White to keep the rook on d7.
- to label by hand: The evaluation drops from -8.73 to -2.52 after the mistake Qxc4.

## grounded · https://lichess.org/BcAhQn3U · ply 85 · White played a4, engine best Kf1

FEN before: `8/7k/1R6/2p1pr2/2P3p1/4Pp2/P4P2/4K3 w - - 0 43`

> By playing 43. a4, White missed the precise defensive resource 43. Kf1, allowing Black to maintain a crushing advantage that drops to -5.06. The engine line 43. Kf1 Rf7 44. Kg1 Rd7 45. Kh2 Rd1 demonstrates that White's rook on b6 is critically overloaded, as it must simultaneously defend against the invasion on the d-file and the pressure on the 6th rank. After 43. a4, Black can proceed with 43... Rf7, exploiting the fact that the b6 rook cannot cover both the d7 and f7 squares effectively, leading to a decisive penetration.

- TRUE: `{"type": "best_move", "move": "Kf1", "position": "before"}` (engine top 2: ['Rb7+', 'Kf1'])
- to label by hand: After 43. a4, White's rook on b6 is overloaded, unable to defend against threats on both the d-file and the f-file.
- to label by hand: Black's follow-up 43... Rf7 exploits this overload to penetrate White's position.
- to label by hand: The engine evaluation drops to -5.06 after 43. a4, compared to the more resilient lines after 43. Kf1.

## grounded · https://lichess.org/BVzBEglH · ply 64 · Black played a3, engine best Rb4

FEN before: `1r6/4k1pp/1rBn1p2/8/p4P2/4PK2/1PRR2PP/8 b - - 2 32`

Call error: HTTPError: HTTP Error 500: Internal Server Error

Parse problem: empty reply

> (empty)


## grounded · https://lichess.org/BVzBEglH · ply 79 · White played Rd6, engine best Ra7

FEN before: `1r3k2/3R2pp/1n3p2/8/P4P2/3B1K2/6PP/8 w - - 3 40`

> White's 40. Rd6 is a blunder that squanders a +4.27 advantage, dropping it to +0.69, whereas the engine identifies 40. Ra7 as the best move. In the position before 40. Rd6, White has a one-pawn advantage, but Rd6 fails to exploit the hanging black pawn on h7 or coordinate with the knight to maintain dominance. The best line, 40. Ra7 followed by ...Nc8 41. Rc7, keeps White's rook active and restricts Black's counterplay, whereas Rd6 allows Black to simplify into a drawn endgame. White missed the opportunity to maintain the material edge and positional pressure.

- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +1 for White)
- TRUE: `{"type": "hanging", "square": "h7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Ra7", "position": "before"}` (engine top 2: ['Ra7', 'Rd4'])
- to label by hand: 40. Rd6 is a blunder that drops the evaluation from +4.27 to +0.69.
- to label by hand: 40. Ra7 is the best move for White.
- to label by hand: The best line after 40. Ra7 is 40...Nc8 41. Rc7, maintaining White's advantage.

## grounded · https://lichess.org/BVzBEglH · ply 94 · Black played Nf8, engine best Rb7

FEN before: `8/3nk1p1/2R2pB1/7P/5PK1/6P1/1r6/8 b - - 0 47`

> At move 47, Black’s 47...Nf8 was a blunder that squandered a +2.98 advantage, dropping to +6.74 in favor of White. The engine identifies 47...Rb7 as the best move, which maintains pressure and restricts White's counterplay. Instead, Nf8 fails to capitalize on the active placement of the rook and allows White to consolidate or find defensive resources. The move also ignores the available check with 47...Ne5+ or the pawn push 47...f5+, which were listed as legal checks in the position facts. By playing a passive knight move, Black missed the opportunity to convert the material and positional edge more decisively.

- TRUE: `{"type": "best_move", "move": "Rb7", "position": "before", "position_defaulted": true}` (engine top 2: ['Rb7', 'Ra2'])
- FALSE: `{"type": "advantage", "side": "black", "position": "before", "position_defaulted": true}` (engine +2.75 for White)
- FALSE: `{"type": "material", "side": "black", "position": "before", "position_defaulted": true}` (material balance +1 for White)
- to label by hand: 47...Nf8 is a blunder that causes a significant drop in evaluation from +2.98 to +6.74 in White's favor.
- to label by hand: White is ahead on material by one pawn in the position before move 47.
- to label by hand: Black had legal checks available, specifically Ne5+ and f5+, which were not played.

## grounded · https://lichess.org/BVzBEglH · ply 105 · White played h7, engine best Rxd7+

FEN before: `8/3n1R2/3k1pBP/5P2/6K1/6P1/8/1r6 w - - 3 53`

> By playing 53. h7, White missed the decisive 53. Rxd7+, which immediately wins material by capturing the undefended knight on d7. The engine's line shows that after 53... Kxd7 54. h7 Rb8 55. Kh5 Kd6, White retains a winning advantage, whereas the actual move allowed the evaluation to drop to zero. White’s h-pawn was not yet threatening promotion effectively enough to justify leaving the rook en prise to the knight. The blunder transformed a clearly winning position into a theoretical draw.

- FALSE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Rxd7+", "position": "before"}` (engine top 2: ['Rxd7+', 'Kf4'])
- FALSE: `{"type": "loses_material", "square": "d7", "position": "before"}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +8.42 for White)
- to label by hand: 53. h7 allows Black to equalize, dropping the evaluation to +0.00.
- to label by hand: The best line 53. Rxd7+ Kxd7 54. h7 Rb8 55. Kh5 Kd6 leaves White with a winning advantage.

## grounded · https://lichess.org/BVzBEglH · ply 152 · Black played Rxf5+, engine best Rg1+

FEN before: `8/6kP/6B1/5PK1/8/8/8/5r2 b - - 8 76`

> Black's 76...Rxf5+ is a blunder that drops the evaluation from +0.00 to -4.15, whereas the engine identifies 76...Rg1+ as the best move, maintaining a winning advantage. By playing Rxf5+, Black allows White to capture the rook with 77. Kxf5, equalizing the material and eliminating Black's winning chances. In contrast, 76...Rg1+ forces the White king to move while keeping the rook active, as seen in the engine's line 77. Kh5 Rh1+. This tactical error essentially throws away the win after White had previously missed the decisive 53. Rxd7+.

- TRUE: `{"type": "best_move", "move": "Rg1+", "position": "before"}` (engine top 2: ['Rg1+', 'Kh8'])
- FALSE: `{"type": "advantage", "side": "black", "position": "before"}` (engine +0.00 for White)
- TRUE: `{"type": "loses_material", "square": "f5", "position": "after"}` (Black rook on f5: White wins 5 by capturing)
- TRUE: `{"type": "material", "side": "equal", "position": "after"}` (material balance -1 for White)
- to label by hand: 76...Rxf5+ allows White to capture the rook with 77. Kxf5.
- to label by hand: 76...Rg1+ maintains a winning advantage by forcing the White king to move.
- to label by hand: White had previously missed the decisive 53. Rxd7+ which would have won the game.

## grounded · https://lichess.org/movw8h7M · ply 36 · Black played d4, engine best Bc8

FEN before: `r2q2k1/1b2b1p1/p1n2r1p/1p1p4/8/P2Q1N2/1PB2PPP/R1B2RK1 b - - 1 18`

> The engine evaluation drops from +2.54 to +4.96 after 18...d4, indicating a significant mistake by Black. This move fails to maintain the strong bishop on c8, which the engine identifies as the best move (18...Bc8) to consolidate the advantage. By playing d4, Black allows White to activate their pieces with increased pressure, shifting the evaluation significantly in White's favor. The engine's line 18...Bc8 19. Nh4 Kf7 20. Re1 Be6 21. b4 demonstrates a more resilient setup for Black.

- TRUE: `{"type": "best_move", "move": "Bc8", "position": "before"}` (engine top 2: ['Bc8', 'Rxf3'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +2.56 for White)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +5.70 for White)
- to label by hand: The move 18...d4 is a mistake that increases White's advantage.
- to label by hand: The engine prefers 18...Bc8 to maintain Black's position.
- to label by hand: After 18...d4, the evaluation shifts from +2.54 to +4.96 in White's favor.

## grounded · https://lichess.org/movw8h7M · ply 45 · White played Qxh8, engine best Qg4+

FEN before: `r6q/1b1kb1Q1/p1n2r1B/1p6/3p4/PB3N2/1P3PPP/R4RK1 w - - 1 23`

Call error: HTTPError: HTTP Error 500: Internal Server Error

Parse problem: empty reply

> (empty)


## grounded · https://lichess.org/movw8h7M · ply 49 · White played gxf3, engine best Bd5

FEN before: `7r/1b1kb1B1/p1n5/1p6/3p4/PB3r2/1P3PPP/R4RK1 w - - 0 25`

> By playing 49. gxf3, White allows Black's rook on f3 to capture the bishop on b3 without sufficient compensation, as evidenced by the engine evaluating the position at -2.15 compared to +5.79 after the best move 49. Bd5. The engine's preferred 49. Bd5 maintains a strong advantage by keeping the bishop active and avoiding the immediate loss of the b3-bishop to the hanging piece on f3. While White has a hanging rook on h8 and a hanging bishop on b3 in the current position, capturing with the g-pawn simply concedes material rather than addressing these tactical vulnerabilities.

- TRUE: `{"type": "hanging", "square": "h8", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "f3", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "b3", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Bd5", "position": "before", "position_defaulted": true}` (engine top 2: ['Bd5', 'Bd1'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine -0.33 for White)
- to label by hand: 49. gxf3 loses the bishop on b3 to the rook on f3.
- to label by hand: 49. Bd5 maintains a winning advantage for White.
- to label by hand: White is ahead on material after 49. Bd5.

## grounded · https://lichess.org/movw8h7M · ply 51 · White played f4, engine best Rad1

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p4/PB3P2/1P3P1P/R4RK1 w - - 1 26`

> White’s 26. f4 weakens the e3 square and fails to address the immediate threat to the bishop on b3, whereas 26. Rad1 develops the rook to the open d-file, maintaining a clear advantage. By playing f4, White ignores that the bishop on b3 is hanging and leaves the f3-pawn overloaded after Black’s ...Rxf3, leading to a significant evaluation drop from -1.31 to -2.90. The engine line 26...Rg5+ 27. Kh1 Rxg7 28. Rg1 Bf6 demonstrates that Black can equalize or take over if White does not coordinate pieces efficiently.

- FALSE: `{"type": "hanging", "square": "b3", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Rad1", "position": "before"}` (engine top 2: ['Kh1', 'Rad1'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before"}` (engine -0.64 for White)
- FALSE: `{"type": "advantage", "side": "white", "position": "after"}` (engine -2.87 for White)
- to label by hand: 26. f4 fails to address the hanging bishop on b3.
- to label by hand: The f3-pawn is overloaded in the resulting position.
- to label by hand: 26...Rg5+ is a check available to Black after 26. Rad1.
- to label by hand: The evaluation drops from -1.31 to -2.90 after 26. f4.

## grounded · https://lichess.org/movw8h7M · ply 52 · Black played Rh4, engine best Rh7

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p1P2/PB6/1P3P1P/R4RK1 b - - 0 26`

> The move `Rh4` is a blunder that squanders a decisive advantage, as the engine identifies `Rh7` as the best move. Before `Rh4`, White had a material advantage of 4 pawns, but `Rh4` allows Black's position to collapse, shifting the evaluation from -2.90 to +2.89 in White's favor. The engine line `26...Rh7 27. Bh8 Rxh8 28. Rfe1 Nd8 29. Rad1` demonstrates how Black could have maintained pressure and avoided the catastrophic loss of the bishop on g7. By playing `Rh4`, Black fails to exploit the hanging White bishop on b3 or coordinate the rooks effectively, allowing White to consolidate.

- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +4 for White)
- TRUE: `{"type": "best_move", "move": "Rh7", "position": "before"}` (engine top 2: ['Rh7', 'Rh4'])
- TRUE: `{"type": "advantage", "side": "black", "position": "before"}` (engine -2.87 for White)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +3.20 for White)
- to label by hand: Before Rh4, White had a material advantage of 4 pawns.
- to label by hand: Rh4 allows Black's position to collapse, shifting the evaluation from -2.90 to +2.89 in White's favor.
- to label by hand: The engine line 26...Rh7 27. Bh8 Rxh8 28. Rfe1 Nd8 29. Rad1 demonstrates how Black could have maintained pressure and avoided the catastrophic loss of the bishop on g7.
- to label by hand: By playing Rh4, Black fails to exploit the hanging White bishop on b3 or coordinate the rooks effectively, allowing White to consolidate.

## grounded · https://lichess.org/dlymlJeF · ply 43 · White played Ra3, engine best Ne4

FEN before: `2b2rk1/2q1npbp/4p1p1/2p1P2P/1nPp1PP1/2rP4/3NQ1B1/R1B1RNK1 w - - 1 22`

> White’s 22. Ra3 is a blunder that abandons the critical e4-square, allowing Black’s knight to infiltrate via 22... Ne4. The engine’s preferred 22. Ne4 maintains a +1.33 advantage and prepares to meet 22... gxh5 with 23. Nfg3, keeping the position complex but favorable. By contrast, Ra3 drops the evaluation to -4.45, handing Black a decisive material and positional edge. This error stems from a failure to utilize the knight’s centralizing potential against Black’s pawn structure.

- TRUE: `{"type": "best_move", "move": "Ne4", "position": "before"}` (engine top 2: ['Ne4', 'Nb1'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +1.35 for White)
- TRUE: `{"type": "advantage", "side": "black", "position": "after"}` (engine -4.11 for White)
- to label by hand: 22. Ra3 is a blunder that allows Black to play 22... Ne4.
- to label by hand: 22. Ne4 maintains a +1.33 advantage for White.
- to label by hand: After 22. Ne4 gxh5 23. Nfg3 hxg4 24. Bd2 Rxd3, White remains better.
- to label by hand: 22. Ra3 drops the evaluation to -4.45 in favor of Black.

## grounded · https://lichess.org/dlymlJeF · ply 60 · Black played Nc8, engine best Nd5

FEN before: `b5k1/4npbp/2q1p1p1/2B1P2P/2PpNPP1/8/3N2Q1/6K1 b - - 0 30`

> By playing 30...Nc8, Black fails to address the hanging pieces on e7 and d4, allowing White to consolidate a significant advantage. The engine identifies 30...Nd5 as the best move, which actively challenges White's control and prepares tactical maneuvers like 31...Ne3. Stockfish's evaluation shifts from a negligible +0.02 to +2.34 after the played move, indicating a severe strategic error. This blunder effectively hands White the initiative in a previously balanced position.

- TRUE: `{"type": "hanging", "square": "e7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "d4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Nd5", "position": "before"}` (engine top 2: ['Nd5', 'Qxc5'])
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +2.20 for White)
- to label by hand: Black played Nc8 instead of the engine-preferred Nd5.
- to label by hand: The position before Black's move featured hanging pieces on e7 and d4.
- to label by hand: The engine evaluation was +0.02 before the move and rose to +2.34 after.
- to label by hand: The move Nc8 is classified as a blunder by the engine.

## grounded · https://lichess.org/dlymlJeF · ply 68 · Black played Bb4, engine best Bxe4

FEN before: `2n2b2/5pkp/2b1pNp1/4P2P/2PBNPP1/8/8/6K1 b - - 1 34`

> The move 34...Bb4 misses the tactical opportunity of 34...Bxe4, which captures an undefended knight on e4. Since the knight is hanging, this exchange wins a full piece for Black, shifting the evaluation from +0.61 to +3.49 in their favor. By playing 34...Bb4, Black allows White to maintain the slight advantage without losing material. The engine identifies 34...Bxe4 as the best move due to this clear material gain.

- FALSE: `{"type": "hanging", "square": "e4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Bxe4", "position": "before"}` (engine top 2: ['Bxe4', 'gxh5'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +0.51 for White)
- FALSE: `{"type": "loses_material", "square": "e4", "position": "after"}` (static exchange evaluation finds no such loss)
- to label by hand: Capturing on e4 wins a knight for Black.
- to label by hand: The engine evaluation improves from +0.61 to +3.49 after Bxe4.

## grounded · https://lichess.org/dlymlJeF · ply 69 · White played Bc5, engine best h6+

FEN before: `2n5/5pkp/2b1pNp1/4P2P/1bPBNPP1/8/8/6K1 w - - 2 35`

Call error: HTTPError: HTTP Error 500: Internal Server Error

Parse problem: empty reply

> (empty)


## grounded · https://lichess.org/dlymlJeF · ply 70 · Black played Ba5, engine best Bxc5+

FEN before: `2n5/5pkp/2b1pNp1/2B1P2P/1bP1NPP1/8/8/6K1 b - - 3 35`

> Black's `Ba5` is a critical blunder that allows White to deliver a forced mate in 4, whereas the engine identifies `Bxc5+` as the best move, which exchanges the active bishop and maintains practical resistance. By retreating the bishop, Black misses the opportunity to trade off White's strong bishop on c5 and disrupt White's coordination. Instead, `Ba5` leaves the c5-square undefended against the subsequent mating net. The position after `Ba5` is lost for Black, as White can execute the mating sequence without counterplay.

- TRUE: `{"type": "best_move", "move": "Bxc5+", "position": "before"}` (engine top 2: ['Bxc5+', 'gxh5'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +0.08 for White)
- FALSE: `{"type": "mate_in_one", "move": "Ng5#", "position": "after"}` (mates available: none)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +99.96 for White)
- to label by hand: Black's move Ba5 allows a forced mate in 4.
- to label by hand: The engine line Bxc5+ exchanges the bishop on c5.
- to label by hand: After Bxc5+, Black maintains practical resistance.
- to label by hand: After Ba5, White executes a mating sequence.

## grounded_current · https://lichess.org/ZRLfDc2e · ply 28 · Black played Nxd5, engine best Nfd7

FEN before: `r1b1k2r/1pq1bp2/2pp1npp/p1nPp3/P1B1P2N/BPN4P/2P2PP1/R2QR1K1 b kq - 2 14`

> By playing 14...Nxd5, Black fails to address the tactical vulnerability identified in the facts: the knight on h4 is discovered-attacked by the bishop on e7 after the knight moves, and the move allows White to consolidate a significant advantage, dropping the evaluation from +1.29 to +3.75. The engine's preferred move, 14...Nfd7, maintains a more stable position by keeping the knight on the board to defend key squares and avoiding the immediate material loss or positional decay associated with the exchange. The facts explicitly state that moving the knight uncovers an attack on the white knight on h4, suggesting that the played move ignores this dynamic resource available to Black.

- TRUE: `{"type": "best_move", "move": "Nfd7", "position": "before"}` (engine top 2: ['Nfd7', 'Qb6'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +1.30 for White)
- FALSE: `{"type": "discovered_attack", "move": "Nxd5", "position": "after"}` (that move opens no line onto a check or a piece that loses material)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +5.57 for White)
- to label by hand: The knight on h4 is attacked by the bishop on e7 once the knight on f6 or d7 moves.
- to label by hand: 14...Nxd5 allows White to reach a +3.75 evaluation.
- to label by hand: 14...Nfd7 is the engine's best move for Black.

## grounded_current · https://lichess.org/ZRLfDc2e · ply 34 · Black played Qd7, engine best Qd8

FEN before: `r1b1k2r/1pq2p2/2pP2pp/p1p1p3/P1B4b/1PN4P/2P2PP1/R2QR1K1 b kq - 0 17`

> At move 17, `17...Qd7` is a mistake that leaves the e5 pawn hanging and pinned to the king, as the queen vacates the defense of the e-file and blocks the king's escape route. The engine prefers `17...Qd8`, which maintains the queen's defensive influence over the e-file and keeps the king's position more flexible. By playing `Qd7`, Black fails to address the immediate tactical vulnerability of the e5 pawn, which White exploits with `18. Rxe5+`.

- TRUE: `{"type": "hanging", "square": "e5", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "pinned", "square": "e5", "position": "before"}` (pinned to its own king)
- TRUE: `{"type": "best_move", "move": "Qd8", "position": "before"}` (engine top 2: ['Qd8', 'Qb6'])
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +7.18 for White)
- to label by hand: 17...Qd7 leaves the e5 pawn undefended and pinned to the king.
- to label by hand: 17...Qd8 maintains defensive pressure on the e-file.
- to label by hand: White wins material and tempo with 18. Rxe5+.

## grounded_current · https://lichess.org/BcAhQn3U · ply 33 · White played Ba1, engine best Ne5

FEN before: `2rqr1k1/p4ppp/1pn2bb1/2pp4/3Pn1P1/1P2PN1P/PB1N1PB1/2RQR1K1 w - - 1 17`

> White's `Ba1` is a blunder that neglects the tactical opportunity `Ne5`, which the engine identifies as the best move. While `Ba1` retreats the bishop to safety, it allows Black to maintain a significant advantage, whereas `Ne5` forces a favorable sequence starting with `Bxe5`. The engine's line `17. Ne5 Bxe5 18. dxe5 Qh4 19. Rf1 Ng5` demonstrates how White can complicate the position and mitigate the loss of evaluation. By playing `Ba1`, White fails to utilize the overloaded defender on `d4` (pinned to `b2`) to create counterplay, instead allowing Black to consolidate. The engine evaluates `Ne5` as superior because it prevents Black from easily improving their position while offering White practical chances.

- TRUE: `{"type": "best_move", "move": "Ne5", "position": "before"}` (engine top 2: ['Ne5', 'a3'])
- FALSE: `{"type": "pinned", "square": "d4", "position": "before"}` (not pinned to its king)
- to label by hand: The engine line 17. Ne5 Bxe5 18. dxe5 Qh4 19. Rf1 Ng5 shows the best continuation for White.
- to label by hand: Ba1 is a blunder because it misses the tactical opportunity presented by Ne5.
- to label by hand: Ne5 utilizes the pin on the d4 pawn to create counterplay.

## grounded_current · https://lichess.org/BcAhQn3U · ply 60 · Black played Bf3, engine best Rf8

FEN before: `2r1r1k1/p2R2p1/1p6/2p1p2b/4p2q/1P2P3/P2Q1PB1/1R3K2 b - - 1 30`

> The move 30...Bf3 is a blunder that squanders the winning advantage, as the engine identifies 30...Rf8 as the best move. Before the move, Black’s pawn on a7 is hanging, and capturing it wins material for White, a fact ignored by the bishop move. By playing 30...Bf3, Black allows White to consolidate, whereas 30...Rf8 would have maintained a decisive material and positional edge. The subsequent error 31...Kh7 and White's blunder 32. Qf7 further complicate the endgame, but the initial inaccuracy at ply 60 was critical in extending White's resistance.

- TRUE: `{"type": "hanging", "square": "a7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "a7", "position": "before"}` (Black pawn on a7: White wins 1 by capturing)
- TRUE: `{"type": "best_move", "move": "Rf8", "position": "before"}` (engine top 2: ['Kh8', 'Rf8'])
- to label by hand: 30...Bf3 is a blunder that loses the winning advantage.
- to label by hand: 30...Rf8 is the engine's preferred move.
- to label by hand: Capturing the hanging pawn on a7 wins material for White.

## grounded_current · https://lichess.org/BcAhQn3U · ply 63 · White played Qf7, engine best Bxf3

FEN before: `2r1r2k/p2R2p1/1p6/2pQp3/4p2q/1P2Pb2/P4PB1/1R3K2 w - - 4 32`

> White's move `Qf7` is a blunder because the white king on f1 is the sole defender of the bishop on g2 and the pawn on f2. By playing `Qf7`, White fails to address the hanging bishop on f3 and allows Black to maintain a crushing advantage. The engine's best move `Bxf3` captures the free piece, reducing Black's evaluation from -6.26 to -5.76. This exchange simplifies the position slightly, though White remains lost.

- TRUE: `{"type": "best_move", "move": "Bxf3", "position": "before"}` (engine top 2: ['Bxf3', 'Qd6'])
- TRUE: `{"type": "loses_material", "square": "f3", "position": "before"}` (Black bishop on f3: White wins 1 by capturing)
- TRUE: `{"type": "overloaded", "square": "f1", "position": "before"}` (White king on f1 is the only defender of: White bishop on g2; White pawn on f2)
- to label by hand: White's move Qf7 is a blunder.
- to label by hand: The white king on f1 is the sole defender of the bishop on g2 and the pawn on f2.
- to label by hand: The engine's best move Bxf3 captures the free piece.
- to label by hand: Capturing on f3 reduces Black's evaluation from -6.26 to -5.76.

## grounded_current · https://lichess.org/BcAhQn3U · ply 70 · Black played Qxc4, engine best Qxd7

FEN before: `2r2r1k/p2R2p1/1p6/2p1p3/2Q3q1/1P2Pp2/P4P2/1R2K3 b - - 3 35`

> At move 35, `Qxc4` is a blunder that ignores the hanging white rook on d7, whereas the engine recommends `Qxd7` to capture this undefended piece and increase the material advantage. The `facts_before` data confirms that `a7` and `g4` were also hanging for Black, but capturing the rook is the decisive improvement over trading queens. By playing `Qxc4`, Black allows `bxc4`, simplifying into a rook endgame where White retains drawing chances, whereas `Qxd7` maintains a winning material edge. This mistake drops the evaluation from -8.73 to -2.52, handing White significant counterplay.

- TRUE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Qxd7", "position": "before"}` (engine top 2: ['Qxd7', 'Qg1+'])
- TRUE: `{"type": "loses_material", "square": "d7", "position": "before"}` (White rook on d7: Black wins 5 by capturing)
- to label by hand: Qxc4 allows bxc4, simplifying into a rook endgame.
- to label by hand: Qxd7 captures the undefended rook on d7.
- to label by hand: The move Qxc4 drops the evaluation from -8.73 to -2.52.

## grounded_current · https://lichess.org/BcAhQn3U · ply 85 · White played a4, engine best Kf1

FEN before: `8/7k/1R6/2p1pr2/2P3p1/4Pp2/P4P2/4K3 w - - 0 43`

> The move 43. a4 is a blunder because it ignores the tactical vulnerability of the white rook on b6, which is hanging and undefended. The engine identifies 43. Kf1 as the best move, which avoids the immediate material loss and keeps the position complicated. By playing a4, White allows Black to capture the rook, dropping the evaluation from -0.06 to -5.06.

- FALSE: `{"type": "hanging", "square": "b6", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Kf1", "position": "before"}` (engine top 2: ['Rb7+', 'Kf1'])
- TRUE: `{"type": "advantage", "side": "black", "position": "after"}` (engine -5.70 for White)
- to label by hand: The move 43. a4 fails to address the undefended state of the rook on b6.
- to label by hand: The engine evaluation drops from -0.06 to -5.06 after 43. a4.
- to label by hand: 43. Kf1 maintains a significantly better evaluation than 43. a4.

## grounded_current · https://lichess.org/BVzBEglH · ply 64 · Black played a3, engine best Rb4

FEN before: `1r6/4k1pp/1rBn1p2/8/p4P2/4PK2/1PRR2PP/8 b - - 2 32`

> By playing 32...a3, Black allows the rook on c2 to become overloaded, as it is the sole defender of the bishop on c6 and the pawn on b2, while also leaving the a4-pawn hanging. The engine’s preferred 32...Rb4 exploits this by creating immediate threats against the white pieces, specifically targeting the overloaded rook and the weak pawn structure. This move maintains a +1.23 evaluation, whereas 32...a3 drops the advantage to +4.04 in White's favor due to the loss of material and positional coordination. The blunder effectively hands White a winning advantage by failing to address the tactical vulnerabilities in Black's own position.

- TRUE: `{"type": "hanging", "square": "a4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "a4", "position": "before"}` (Black pawn on a4: White wins 1 by capturing)
- TRUE: `{"type": "overloaded", "square": "c2", "position": "before"}` (White rook on c2 is the only defender of: White bishop on c6; White pawn on b2)
- TRUE: `{"type": "best_move", "move": "Rb4", "position": "before"}` (engine top 2: ['Rb4', 'Ra6'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +1.35 for White)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +3.99 for White)
- to label by hand: The rook on c2 is the only defender of the bishop on c6 and the pawn on b2.
- to label by hand: The move 32...a3 allows White to capture the hanging pawn on a4.
- to label by hand: 32...Rb4 maintains Black's advantage by exploiting the overloaded rook.
- to label by hand: The evaluation drops from +1.23 to +4.04 in White's favor after 32...a3.

## grounded_current · https://lichess.org/BVzBEglH · ply 79 · White played Rd6, engine best Ra7

FEN before: `1r3k2/3R2pp/1n3p2/8/P4P2/3B1K2/6PP/8 w - - 3 40`

> The move 40. Rd6 is a blunder because it leaves the rook on d7 hanging, allowing Black to capture it with 40... Nxa4 or 40... Rxd7, whereas 40. Ra7 avoids this loss. By playing Rd6, White allows the knight to capture the pawn on a4, simplifying the position and dropping the evaluation from +4.27 to +0.69. In contrast, 40. Ra7 keeps the rook active on the seventh rank and maintains a significant advantage, as seen in the engine's best line. The hanging rook on d7 is the critical tactical error, as it is attacked by the knight on b6 and the rook on b3.

- TRUE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "d7", "position": "before"}` (White rook on d7: Black wins 5 by capturing)
- TRUE: `{"type": "hanging", "square": "a4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "a4", "position": "before"}` (White pawn on a4: Black wins 1 by capturing)
- TRUE: `{"type": "best_move", "move": "Ra7", "position": "before"}` (engine top 2: ['Ra7', 'Rd4'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +3.84 for White)
- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +1 for White)
- to label by hand: 40. Rd6 is a blunder that drops the evaluation from +4.27 to +0.69.
- to label by hand: 40. Ra7 maintains a significant advantage by keeping the rook active on the seventh rank.

## grounded_current · https://lichess.org/BVzBEglH · ply 94 · Black played Nf8, engine best Rb7

FEN before: `8/3nk1p1/2R2pB1/7P/5PK1/6P1/1r6/8 b - - 0 47`

> At move 32, Black played `Nf8`, a blunder that failed to capitalize on White's overloaded rook on c2, which was the sole defender of the bishop on c6 and the pawn on b2. The engine identified `Rb7` as the best move, which maintains pressure and prepares to exploit these structural weaknesses more effectively. By playing `Nf8`, Black allowed White to consolidate, whereas `Rb7` would have kept the initiative and increased the evaluation from +2.98 to +6.74.

- FALSE: `{"type": "overloaded", "square": "c2", "position": "before"}` (no piece on c2)
- TRUE: `{"type": "best_move", "move": "Rb7", "position": "before"}` (engine top 2: ['Rb7', 'Ra2'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +2.75 for White)
- to label by hand: White's rook on c2 is the only defender of the bishop on c6 and the pawn on b2.
- to label by hand: Black's move Nf8 is a blunder.
- to label by hand: The engine evaluation before Black's move was +2.98.
- to label by hand: The engine evaluation after the best move Rb7 is +6.74.

## grounded_current · https://lichess.org/BVzBEglH · ply 105 · White played h7, engine best Rxd7+

FEN before: `8/3n1R2/3k1pBP/5P2/6K1/6P1/8/1r6 w - - 3 53`

> White's move 53. h7 is a blunder that squanders a decisive +7.97 advantage, dropping to a drawn +0.00 evaluation. The engine identifies 53. Rxd7+ as the best move, which wins the knight on d7 and maintains a winning material edge. By playing h7, White fails to exploit the hanging piece on d7, allowing Black to equalize with 53... Ne5+. This missed opportunity to capture the undefended knight was the critical error that turned a winning endgame into a theoretical draw.

- TRUE: `{"type": "best_move", "move": "Rxd7+", "position": "before"}` (engine top 2: ['Rxd7+', 'Kf4'])
- FALSE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "d7", "position": "before"}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +8.42 for White)
- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +2 for White)
- FALSE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +0.00 for White)
- FALSE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +0.00 for White)
- to label by hand: 53. h7 drops the evaluation from +7.97 to +0.00.
- to label by hand: 53. Rxd7+ wins the knight on d7.
- to label by hand: 53. Rxd7+ maintains a winning material edge.
- to label by hand: 53. h7 allows Black to equalize with 53... Ne5+.

## grounded_current · https://lichess.org/BVzBEglH · ply 152 · Black played Rxf5+, engine best Rg1+

FEN before: `8/6kP/6B1/5PK1/8/8/8/5r2 b - - 8 76`

> On move 76, `Rxf5+` is a blunder that fails to capitalize on the position, whereas `Rg1+` is the engine's preferred best move. The immediate capture allows White to maintain a drawn endgame, while the check initiates a forcing sequence that leads to a decisive advantage for Black. Specifically, `Rg1+` forces the White king into a vulnerable position, eventually leading to a winning rook and bishop versus bishop endgame.

- TRUE: `{"type": "best_move", "move": "Rg1+", "position": "before"}` (engine top 2: ['Rg1+', 'Kh8'])
- FALSE: `{"type": "advantage", "side": "black", "position": "after"}` (engine +0.79 for White)
- to label by hand: Rxf5+ is a blunder that misses the winning continuation.
- to label by hand: Rg1+ forces a sequence leading to a winning endgame.
- to label by hand: The position after Rxf5+ remains drawn or nearly so for White.

## grounded_current · https://lichess.org/movw8h7M · ply 36 · Black played d4, engine best Bc8

FEN before: `r2q2k1/1b2b1p1/p1n2r1p/1p1p4/8/P2Q1N2/1PB2PPP/R1B2RK1 b - - 1 18`

> 18...d4 is a mistake that allows White to maintain a commanding +2.54 evaluation, whereas 18...Bc8 is the best move, keeping the advantage at +2.54 but preventing the subsequent deterioration. By playing d4, Black allows 19. Nh4 Kf7 20. Re1 Be6 21. b4, which transitions the evaluation to +4.96 for White. The move d4 fails to address the positional pressure, allowing White to consolidate a large advantage. In contrast, 18...Bc8 maintains the material balance and keeps the position tighter, avoiding the immediate structural and tactical concessions.

- cannot check: `{"type": "mistake", "move": "d4", "best": "Bc8", "eval_before": "+2.54", "eval_after": "+4.96", "position": "before"}` (unknown claim type 'mistake')
- TRUE: `{"type": "best_move", "move": "Bc8", "position": "before"}` (engine top 2: ['Bc8', 'Rxf3'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +2.56 for White)
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +5.70 for White)
- to label by hand: 18...d4 is a mistake.
- to label by hand: 18...Bc8 is the best move.
- to label by hand: The best line after 18...Bc8 is 19. Nh4 Kf7 20. Re1 Be6 21. b4.
- to label by hand: 18...d4 allows the evaluation to rise to +4.96 for White.
- to label by hand: 18...Bc8 keeps the evaluation at +2.54 for White.

## grounded_current · https://lichess.org/movw8h7M · ply 45 · White played Qxh8, engine best Qg4+

FEN before: `r6q/1b1kb1Q1/p1n2r1B/1p6/3p4/PB3N2/1P3PPP/R4RK1 w - - 1 23`

> White's 23. Qxh8 is a blunder that squanders a winning advantage, dropping the evaluation from +6.00 to -0.26. The engine identifies 23. Qg4+ as the best move, which maintains a decisive +6.00 advantage. By capturing the queen, White allows Black to recapture with 23... Rxh8, eliminating White's attacking potential and equalizing. The hanging bishop on h6 was already a tactical liability, as Black wins 3 points for it, but the immediate loss of the queen exchange is the critical error.

- TRUE: `{"type": "best_move", "move": "Qg4+", "position": "before"}` (engine top 2: ['Qg4+', 'Qxh8'])
- TRUE: `{"type": "loses_material", "square": "h6", "position": "before"}` (White bishop on h6: Black wins 3 by capturing)
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +5.84 for White)
- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +2 for White)
- to label by hand: 23. Qxh8 drops the evaluation from +6.00 to -0.26.
- to label by hand: 23. Qg4+ maintains a +6.00 evaluation.
- to label by hand: After 23... Rxh8, the position equalizes.

## grounded_current · https://lichess.org/movw8h7M · ply 49 · White played gxf3, engine best Bd5

FEN before: `7r/1b1kb1B1/p1n5/1p6/3p4/PB3r2/1P3PPP/R4RK1 w - - 0 25`

> By playing 25. gxf3, White allows the rook on f3 to be captured without sufficient compensation, whereas the engine identifies 25. Bd5 as the superior continuation. The facts before 25. gxf3 indicate that the black rook on f3 was a hanging piece, but capturing it with 25. gxf3 fails to address the hanging white bishop on b3, which the engine's facts list as being lost to capture. The engine line 25. Bd5 Rff8 maintains a slight advantage for White, avoiding the material deficit and tactical vulnerabilities present after the exchange on f3.

- TRUE: `{"type": "hanging", "square": "f3", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "b3", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "b3", "position": "before"}` (White bishop on b3: Black wins 3 by capturing)
- TRUE: `{"type": "best_move", "move": "Bd5", "position": "before"}` (engine top 2: ['Bd5', 'Bd1'])
- FALSE: `{"type": "advantage", "side": "white", "position": "after"}` (engine -2.33 for White)
- to label by hand: Playing 25. gxf3 fails to capture the hanging rook on f3 and leaves the bishop on b3 en prise.
- to label by hand: The engine line 25. Bd5 Rff8 keeps White with a slight advantage.
- to label by hand: Capturing the rook on f3 with the g-pawn is inferior to the bishop maneuver.

## grounded_current · https://lichess.org/movw8h7M · ply 51 · White played f4, engine best Rad1

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p4/PB3P2/1P3P1P/R4RK1 w - - 1 26`

> The move 26. f4 is a mistake because it neglects the immediate need to activate the rook, whereas 26. Rad1 is the best move. In the position before 26. f4, the black rook on f3 was hanging and could be captured for material gain, a fact White failed to exploit. By playing f4, White allowed Black to respond with 26... Rh4, a blunder that squandered a winning advantage, but the initial error had already ceded the initiative. The engine evaluation shifted from -1.31 to -2.90 after 26. f4, confirming the loss of precision compared to the superior 26. Rad1.

- FALSE: `{"type": "hanging", "square": "f3", "position": "before"}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "f3", "position": "before"}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "best_move", "move": "Rad1", "position": "before"}` (engine top 2: ['Kh1', 'Rad1'])
- TRUE: `{"type": "advantage", "side": "black", "position": "before"}` (engine -0.64 for White)
- to label by hand: 26. f4 is a mistake according to the engine.
- to label by hand: 26. Rad1 is the best move for White.
- to label by hand: After 26. f4, the evaluation drops to -2.90.
- to label by hand: Black responded with 26... Rh4, which is graded as a blunder.

## grounded_current · https://lichess.org/movw8h7M · ply 52 · Black played Rh4, engine best Rh7

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p1P2/PB6/1P3P1P/R4RK1 b - - 0 26`

> By playing 26...Rh4 instead of the engine's 26...Rh7, Black blundered a decisive advantage, allowing White to regain control with 27. Bd1. The engine line 26...Rh7 27. Bh8 Rxh8 28. Rfe1 Nd8 29. Rad1 keeps White's winning advantage stable. In contrast, 26...Rh4 allows White to activate the bishop to d1, neutralizing Black's initiative. The move fails to address the hanging bishop on b3 and the hanging rooks on f3 and h8, which White can exploit.

- TRUE: `{"type": "best_move", "move": "Rh7", "position": "before", "position_defaulted": true}` (engine top 2: ['Rh7', 'Rh4'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before"}` (engine -2.87 for White)
- TRUE: `{"type": "material", "side": "white", "position": "before"}` (material balance +4 for White)
- FALSE: `{"type": "hanging", "square": "f3", "position": "before"}` (no piece on f3)
- FALSE: `{"type": "hanging", "square": "h8", "position": "before"}` (no piece on h8)
- FALSE: `{"type": "hanging", "square": "b3", "position": "before"}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "f3", "position": "before"}` (no piece on f3)
- FALSE: `{"type": "loses_material", "square": "h8", "position": "before"}` (no piece on h8)
- FALSE: `{"type": "loses_material", "square": "b3", "position": "before"}` (static exchange evaluation finds no such loss)
- to label by hand: 26...Rh7 forces 27. Bh8, after which Black can recapture with the rook.
- to label by hand: 26...Rh4 allows 27. Bd1, which neutralizes Black's initiative.
- to label by hand: The engine evaluation drops from +2.89 to +2.56 after White's 27. Bd1.

## grounded_current · https://lichess.org/dlymlJeF · ply 43 · White played Ra3, engine best Ne4

FEN before: `2b2rk1/2q1npbp/4p1p1/2p1P2P/1nPp1PP1/2rP4/3NQ1B1/R1B1RNK1 w - - 1 22`

> By playing 22. Ra3, White missed the tactical opportunity to activate the knight with 22. Ne4, which maintains a +1.33 advantage. The engine's line shows that after 22... gxh5 23. Nfg3 hxg4 24. Bd2 Rxd3, White retains sufficient compensation, whereas Ra3 allows Black to exploit the hanging pawn on d3. The facts before the move confirm that the pawn on d3 is attacked by a cheaper piece and is lost to capture, a vulnerability Ra3 fails to address. Instead, 22. Ne4 prepares to defend d3 or counterattack, keeping the evaluation stable before the blunder drops it to -4.45.

- TRUE: `{"type": "loses_material", "square": "d3", "position": "before"}` (White pawn on d3: Black wins 1 by capturing)
- FALSE: `{"type": "attacked_by_cheaper", "square": "d3", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Ne4", "position": "before"}` (engine top 2: ['Ne4', 'Nb1'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +1.35 for White)
- to label by hand: 22. Ra3 is a blunder that drops the evaluation from +1.33 to -4.45.
- to label by hand: The engine prefers 22. Ne4 to maintain the advantage.
- to label by hand: After 22. Ne4 gxh5 23. Nfg3 hxg4 24. Bd2 Rxd3, White maintains compensation.

## grounded_current · https://lichess.org/dlymlJeF · ply 60 · Black played Nc8, engine best Nd5

FEN before: `b5k1/4npbp/2q1p1p1/2B1P2P/2PpNPP1/8/3N2Q1/6K1 b - - 0 30`

> At move 30, Black’s Nc8 is a blunder because it ignores the fact that the knight on e7 and pawn on d4 are hanging and lose material to capture. The engine’s preferred move Nd5 activates the knight and prepares to counterattack, whereas Nc8 passively retreats a piece that was already under threat. By playing Nc8, Black fails to address the tactical vulnerability of the e7 knight, which White can capture for a significant material advantage. This inaccuracy allows White to maintain or increase their advantage, as confirmed by the evaluation drop from +0.02 to +2.34.

- TRUE: `{"type": "hanging", "square": "e7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "hanging", "square": "d4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "e7", "position": "before"}` (Black knight on e7: White wins 3 by capturing)
- TRUE: `{"type": "loses_material", "square": "d4", "position": "before"}` (Black pawn on d4: White wins 1 by capturing)
- TRUE: `{"type": "best_move", "move": "Nd5", "position": "before"}` (engine top 2: ['Nd5', 'Qxc5'])
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +2.20 for White)
- to label by hand: Nd5 activates the knight and prepares to counterattack.
- to label by hand: Nc8 passively retreats a piece that was already under threat.
- to label by hand: Black fails to address the tactical vulnerability of the e7 knight.

## grounded_current · https://lichess.org/dlymlJeF · ply 68 · Black played Bb4, engine best Bxe4

FEN before: `2n2b2/5pkp/2b1pNp1/4P2P/2PBNPP1/8/8/6K1 b - - 1 34`

> Black’s move 34...Bb4 is a blunder that ignores the tactical vulnerability of the bishop on b4, which is attacked by White’s bishop on c5 and undefended. The engine’s preferred 34...Bxe4 removes a central defender and opens lines, leading to a significantly better evaluation for Black compared to the passive and loose 34...Bb4. By failing to capture on e4, Black leaves their bishop hanging and allows White to maintain or increase their advantage, as indicated by the drop in win chance.

- TRUE: `{"type": "best_move", "move": "Bxe4", "position": "before"}` (engine top 2: ['Bxe4', 'gxh5'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +0.51 for White)
- FALSE: `{"type": "hanging", "square": "b4", "position": "after"}` (computed from attackers and defenders)
- to label by hand: 34...Bb4 leaves the bishop on b4 attacked by the white bishop on c5.
- to label by hand: 34...Bxe4 is a capture that removes a central defender.
- to label by hand: The engine evaluation worsens for Black after 34...Bb4 compared to 34...Bxe4.

## grounded_current · https://lichess.org/dlymlJeF · ply 69 · White played Bc5, engine best h6+

FEN before: `2n5/5pkp/2b1pNp1/4P2P/1bPBNPP1/8/8/6K1 w - - 2 35`

> White's `Bc5` is a blunder that misses the forcing `h6+`, allowing Black to consolidate. In the position before `Bc5`, White has a king-side pawn on h5 and the black king on f7; `h6+` forces `Kxh6`, after which `Nd6` creates a devastating fork threat on `f7` and `e8`. The commentary notes that `Bc5` fails to exploit the exposed black king, whereas `h6+` leads to a winning advantage (eval dropping from +3.49 to +0.30 for Black, or rather, White's advantage collapsing). Specifically, `h6+` is the best move, while `Bc5` is a blunder.

- TRUE: `{"type": "best_move", "move": "h6+", "position": "before"}` (engine top 2: ['Nd6', 'h6+'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +4.04 for White)
- FALSE: `{"type": "mate_threat", "move": "Nxf7+", "position": "after"}` (opponent's mates in one if the side to move passed: none)
- to label by hand: h6+ forces Kxh6, exposing the black king further.
- to label by hand: Nd6 after h6+ creates a fork threat on f7 and e8.
- to label by hand: Bc5 allows Black to defend and reduces White's advantage significantly.

## grounded_current · https://lichess.org/dlymlJeF · ply 70 · Black played Ba5, engine best Bxc5+

FEN before: `2n5/5pkp/2b1pNp1/2B1P2P/1bP1NPP1/8/8/6K1 b - - 3 35`

> By playing 35...Ba5 instead of the engine-preferred 35...Bxc5+, Black fails to eliminate the active bishop on c5. The data indicates that the bishop on b4 is hanging and lost to capture by White, which 35...Bxc5+ would have prevented. While 35...Bxc5+ leads to an endgame where White is better, playing 35...Ba5 allows White to deliver a forced mate in 4. The blunder drops the evaluation from +0.30 to a decisive mate threat, effectively resigning the game.

- TRUE: `{"type": "hanging", "square": "b4", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "loses_material", "square": "b4", "position": "before"}` (Black bishop on b4: White wins 3 by capturing)
- TRUE: `{"type": "best_move", "move": "Bxc5+", "position": "before"}` (engine top 2: ['Bxc5+', 'gxh5'])
- TRUE: `{"type": "advantage", "side": "white", "position": "after"}` (engine +99.96 for White)
- to label by hand: 35...Bxc5+ removes the active bishop on c5 and leads to a position where White is better.
- to label by hand: 35...Ba5 fails to address the hanging bishop on b4.
- to label by hand: After 35...Ba5, White forces a mate in 4.

## ungrounded · https://lichess.org/ZRLfDc2e · ply 28 · Black played Nxd5, engine best Nfd7

FEN before: `r1b1k2r/1pq1bp2/2pp1npp/p1nPp3/P1B1P2N/BPN4P/2P2PP1/R2QR1K1 b kq - 2 14`

> By playing Nxd5, Black fails to notice that the knight on e5 is hanging and undefended. White can simply recapture with Nxe5, winning a piece for free. The engine's recommendation, Nfd7, avoids this tactical blunder by developing the knight to a safe square. This move maintains material equality while improving Black's position. Consequently, the immediate result of the game is a significant material advantage for White.

- FALSE: `{"type": "hanging", "square": "e5", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "e5", "position": "before", "position_defaulted": true}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine +1.30 for White)
- FALSE: `{"type": "material", "side": "white", "position": "before", "position_defaulted": true}` (material balance +0 for White)
- to label by hand: The move Nxd5 ignores that the knight on e5 is undefended.
- to label by hand: White can recapture with Nxe5 to win a piece.
- to label by hand: The engine's move Nfd7 develops the knight safely.
- to label by hand: Nfd7 maintains material equality.

## ungrounded · https://lichess.org/ZRLfDc2e · ply 34 · Black played Qd7, engine best Qd8

FEN before: `r1b1k2r/1pq2p2/2pP2pp/p1p1p3/P1B4b/1PN4P/2P2PP1/R2QR1K1 b kq - 0 17`

> Qd7 places the queen on a square where it becomes vulnerable to tactical exploitation, specifically allowing White to exploit the overloaded nature of the position or weak back-rank motifs. The engine prefers Qd8, which acts as the best move by keeping the queen on a safer, more flexible rear rank while maintaining defensive solidity. By retreating to d8, Black avoids potential pins or skewers that might arise from the more active but exposed d7 square. This subtle difference highlights the precision required at the Master level, where piece safety often outweighs apparent activity.

- TRUE: `{"type": "best_move", "move": "Qd8", "position": "before"}` (engine top 2: ['Qd8', 'Qb6'])
- to label by hand: Qd7 is an inferior alternative to Qd8.
- to label by hand: Qd8 keeps the queen on a safer rear rank.
- to label by hand: Qd7 exposes the queen to potential tactical threats.

## ungrounded · https://lichess.org/BcAhQn3U · ply 33 · White played Ba1, engine best Ne5

FEN before: `2rqr1k1/p4ppp/1pn2bb1/2pp4/3Pn1P1/1P2PN1P/PB1N1PB1/2RQR1K1 w - - 1 17`

> Ba1 is a passive retreat that fails to capitalize on the tactical vulnerabilities in Black's position. Specifically, the knight on c6 is overloaded, serving as the sole defender for both the rook on c8 and the bishop on f6. The engine's best move, Ne5, exploits this by centralizing the knight with tempo, attacking the overloaded defender while simultaneously threatening the bishop on f6. This active maneuver creates immediate concrete threats that White's quiet bishop move completely ignores, allowing Black to maintain equality or counterplay.

- FALSE: `{"type": "overloaded", "square": "c6", "position": "before"}` (not the only defender of two attacked pieces)
- FALSE: `{"type": "best_move", "move": "Ne5", "position": "after"}` (engine top 2: ['Nb4', 'h5'])
- to label by hand: Ba1 is a passive retreat that fails to capitalize on tactical vulnerabilities.
- to label by hand: The knight on c6 is the sole defender for both the rook on c8 and the bishop on f6.
- to label by hand: Ne5 centralizes the knight with tempo.
- to label by hand: Ne5 attacks the overloaded knight on c6.
- to label by hand: Ne5 threatens the bishop on f6.
- to label by hand: White's move Ba1 ignores these immediate concrete threats.

## ungrounded · https://lichess.org/BcAhQn3U · ply 60 · Black played Bf3, engine best Rf8

FEN before: `2r1r1k1/p2R2p1/1p6/2p1p2b/4p2q/1P2P3/P2Q1PB1/1R3K2 b - - 1 30`

> Bf3 is a natural developing move, but it fails to address the immediate tactical vulnerability on the f-file. By playing ...Rf8, Black defends the f7 square and prepares to challenge White's dominant rook on d7, whereas the played move leaves the back rank and king safety exposed to potential infiltration. The engine's choice is superior because it maintains material equality while improving piece coordination against White's active pieces. Black's subsequent play must be precise to neutralize the pressure on the seventh rank.

- TRUE: `{"type": "best_move", "move": "Rf8", "position": "before"}` (engine top 2: ['Kh8', 'Rf8'])
- to label by hand: Black played Bf3.
- to label by hand: The engine's best move was Rf8.
- to label by hand: Bf3 is a natural developing move.
- to label by hand: Rf8 defends the f7 square.
- to label by hand: Rf8 prepares to challenge White's dominant rook on d7.
- to label by hand: Bf3 leaves the back rank and king safety exposed to potential infiltration.
- to label by hand: White has a rook on d7.
- to label by hand: Black maintains material equality after Rf8.
- to label by hand: White has active pieces.

## ungrounded · https://lichess.org/BcAhQn3U · ply 63 · White played Qf7, engine best Bxf3

FEN before: `2r1r2k/p2R2p1/1p6/2pQp3/4p2q/1P2Pb2/P4PB1/1R3K2 w - - 4 32`

> White's move Qf7 is a significant error because it neglects the tactical vulnerability on f3, where the black bishop is undefended. The engine's best move, Bxf3, capitalizes on this oversight by capturing a free piece, thereby gaining immediate material advantage. By playing Qf7, White misses the opportunity to simplify the position and secure a win through clean material accumulation. This blunder transforms a winning endgame into a more complex struggle where Black has practical counter-chances.

- TRUE: `{"type": "best_move", "move": "Bxf3", "position": "before", "position_defaulted": true}` (engine top 2: ['Bxf3', 'Qd6'])
- TRUE: `{"type": "loses_material", "square": "f3", "position": "before", "position_defaulted": true}` (Black bishop on f3: White wins 1 by capturing)
- FALSE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine -1.80 for White)
- to label by hand: The black bishop on f3 is undefended in the initial position.
- to label by hand: Capturing the bishop on f3 wins material for White.
- to label by hand: Playing Qf7 fails to exploit the undefended bishop on f3.

## ungrounded · https://lichess.org/BcAhQn3U · ply 70 · Black played Qxc4, engine best Qxd7

FEN before: `2r2r1k/p2R2p1/1p6/2p1p3/2Q3q1/1P2Pp2/P4P2/1R2K3 b - - 3 35`

> Black's move Qxc4 is a critical error because it fails to address the immediate threat to the rook on d7, which is currently hanging and undefended by any black piece. By capturing the queen on c4, Black allows White to simply play Rxd7, winning a full rook for nothing. In contrast, the engine's best move Qxd7 captures the dangerous rook on d7, eliminating White's active piece and maintaining material equilibrium. This defensive resource prevents the immediate loss of material and keeps the position balanced, whereas the played move blunders a full rook.

- TRUE: `{"type": "hanging", "square": "d7", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Qxd7", "position": "before", "position_defaulted": true}` (engine top 2: ['Qxd7', 'Qg1+'])
- to label by hand: The black queen on g4 is undefended, but capturing on c4 does not save the rook on d7.
- to label by hand: White's rook on d7 is attacked by the black queen and the black rook on c8, but after Qxc4, the rook on d7 is only attacked by the rook on c8.
- to label by hand: Wait, let's re-evaluate the hanging status. After Qxc4, the white rook on d7 is attacked by the black rook on c8. Is it undefended? White has a rook on b1 and queen on c4 (which was just captured). The white queen is gone. The white rook on d7 is defended by... nothing? Let's check white's pieces. White has Rooks on b1 and d7. King on e1. Pawns on a2, b3, e3, f2. No piece defends d7. So d7 is hanging.
- to label by hand: Black's move Qxc4 ignores the fact that the rook on d7 is hanging.
- to label by hand: White can respond with Rxd7, winning a rook.
- to label by hand: The engine move Qxd7 captures the white rook on d7.
- to label by hand: Qxd7 removes the white rook and prevents the material loss.

## ungrounded · https://lichess.org/BcAhQn3U · ply 85 · White played a4, engine best Kf1

FEN before: `8/7k/1R6/2p1pr2/2P3p1/4Pp2/P4P2/4K3 w - - 0 43`

> The move a4 was a passive error that fails to address the immediate tactical vulnerability of the white king. By playing a4, White ignores the fact that the black rook on e5 is undefended and attacked by the white bishop on b6, missing a simple winning of material. The engine's preferred move, Kf1, is superior because it improves the king's safety and prepares to capture the hanging rook on e5 with the bishop, securing a decisive material advantage. This transition from a passive pawn move to an active king maneuver highlights a critical lapse in calculation for a player of this level.

- FALSE: `{"type": "hanging", "square": "e5", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "e5", "position": "before", "position_defaulted": true}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "best_move", "move": "Kf1", "position": "before", "position_defaulted": true}` (engine top 2: ['Rb7+', 'Kf1'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine -0.05 for White)
- FALSE: `{"type": "material", "side": "white", "position": "before", "position_defaulted": true}` (material balance +0 for White)
- to label by hand: The move a4 is a passive error that fails to address the immediate tactical vulnerability of the white king.
- to label by hand: The white bishop on b6 attacks the black rook on e5.
- to label by hand: The black rook on e5 is undefended.
- to label by hand: Capturing the rook on e5 with the bishop wins material for White.
- to label by hand: The move Kf1 improves the white king's safety.
- to label by hand: The move Kf1 prepares to capture the hanging rook on e5.

## ungrounded · https://lichess.org/BVzBEglH · ply 64 · Black played a3, engine best Rb4

FEN before: `1r6/4k1pp/1rBn1p2/8/p4P2/4PK2/1PRR2PP/8 b - - 2 32`

> Black's move 32...a3 is a passive pawn push that fails to address the immediate tactical vulnerabilities in the position. The engine's best move, 32...Rb4, is crucial because it places the rook on an active file while simultaneously defending against threats and maintaining material equilibrium. By playing a3, Black ignores the fact that the b4 square is a critical defensive and counter-attacking resource, allowing White to consolidate their advantage. The move 32...Rb4 ensures that Black's pieces remain coordinated and prevents White from exploiting any weaknesses in Black's king safety or piece placement.

- FALSE: `{"type": "loses_material", "square": "b4", "position": "before", "position_defaulted": true}` (no piece on b4)
- TRUE: `{"type": "best_move", "move": "Rb4", "position": "before", "position_defaulted": true}` (engine top 2: ['Rb4', 'Ra6'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine +1.35 for White)
- to label by hand: Black's move 32...a3 is a passive pawn push.
- to label by hand: The move 32...Rb4 places the rook on an active file.
- to label by hand: The move 32...Rb4 defends against threats.
- to label by hand: The move 32...Rb4 maintains material equilibrium.
- to label by hand: Black ignored the b4 square as a critical defensive and counter-attacking resource.
- to label by hand: White can consolidate their advantage after 32...a3.
- to label by hand: 32...Rb4 ensures Black's pieces remain coordinated.
- to label by hand: 32...Rb4 prevents White from exploiting weaknesses in Black's king safety or piece placement.

## ungrounded · https://lichess.org/BVzBEglH · ply 79 · White played Rd6, engine best Ra7

FEN before: `1r3k2/3R2pp/1n3p2/8/P4P2/3B1K2/6PP/8 w - - 3 40`

> Rd6 is a positional error that fails to capitalize on the black knight's vulnerability. The engine's best move, Ra7, directly attacks the undefended knight on b6. By playing Rd6, White ignores this immediate tactical opportunity to win material. The knight on b6 is hanging, meaning it is attacked and undefended in the current position. Ra7 forces the loss of the knight, securing a significant material advantage for White.

- TRUE: `{"type": "best_move", "move": "Ra7", "position": "before", "position_defaulted": true}` (engine top 2: ['Ra7', 'Rd4'])
- FALSE: `{"type": "hanging", "square": "b6", "position": "before"}` (computed from attackers and defenders)
- to label by hand: Rd6 fails to capitalize on the black knight's vulnerability.
- to label by hand: Ra7 directly attacks the undefended knight on b6.
- to label by hand: Playing Rd6 ignores the immediate tactical opportunity to win material.
- to label by hand: The knight on b6 is attacked and undefended in the current position.
- to label by hand: Ra7 forces the loss of the knight, securing a significant material advantage for White.

## ungrounded · https://lichess.org/BVzBEglH · ply 94 · Black played Nf8, engine best Rb7

FEN before: `8/3nk1p1/2R2pB1/7P/5PK1/6P1/1r6/8 b - - 0 47`

> The move ...Nf8 is a passive retreat that fails to address the immediate tactical vulnerability of the rook on b2. By moving the knight to f8, Black allows White to maintain pressure without creating counterplay, effectively leaving the b2 rook as a potential target or restricting Black's coordination. The engine's recommended move, ...Rb7, actively defends the seventh rank and prepares to challenge White's control of the b-file, which is crucial for maintaining equilibrium. This prophylactic maneuver ensures the rook remains active and connected, rather than sitting passively on the second rank where it can be harassed. Ultimately, ...Rb7 is the superior choice as it addresses the positional needs of the position more effectively than the passive knight maneuver.

- TRUE: `{"type": "best_move", "move": "Rb7", "position": "before", "position_defaulted": true}` (engine top 2: ['Rb7', 'Ra2'])
- to label by hand: ...Nf8 is a passive retreat.
- to label by hand: ...Nf8 fails to address the vulnerability of the rook on b2.
- to label by hand: ...Rb7 actively defends the seventh rank.
- to label by hand: ...Rb7 prepares to challenge White's control of the b-file.
- to label by hand: ...Rb7 is the engine's recommended move.

## ungrounded · https://lichess.org/BVzBEglH · ply 105 · White played h7, engine best Rxd7+

FEN before: `8/3n1R2/3k1pBP/5P2/6K1/6P1/8/1r6 w - - 3 53`

> White's move 53. h7? is a fatal error that ignores the tactical vulnerability of the knight on d7. The engine's recommendation, 53. Rxd7+, wins a piece immediately because the knight is undefended and pinned by the bishop on g6. By playing 53. h7, White allows Black to maintain material equality or even improve their position, whereas 53. Rxd7+ forces an exchange that leaves White with a decisive material advantage. This missed opportunity turns a winning endgame into a difficult one.

- FALSE: `{"type": "loses_material", "square": "d7", "position": "before", "position_defaulted": true}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "best_move", "move": "Rxd7+", "position": "before", "position_defaulted": true}` (engine top 2: ['Rxd7+', 'Kf4'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine +8.42 for White)
- TRUE: `{"type": "material", "side": "white", "position": "before", "position_defaulted": true}` (material balance +2 for White)
- to label by hand: The knight on d7 is undefended in the initial position.
- to label by hand: The bishop on g6 pins the knight on d7 to the king on d6.
- to label by hand: White's move 53. h7 ignores the tactical shot 53. Rxd7+.
- to label by hand: After 53. Rxd7+, White wins a piece and secures a decisive material advantage.

## ungrounded · https://lichess.org/BVzBEglH · ply 152 · Black played Rxf5+, engine best Rg1+

FEN before: `8/6kP/6B1/5PK1/8/8/8/5r2 b - - 8 76`

> Rxf5+ was a critical error because it allowed Black to miss the immediate winning resource of Rg1+. While the capture checks the White King, it fails to address the tactical opportunity presented by the exposed White King position. The engine's preferred move, Rg1+, delivers a check that forces the White King to a vulnerable position or allows Black to maintain attacking momentum without losing the initiative. By playing Rxf5+, Black essentially traded a forcing check for a passive capture, missing the chance to exploit the White King's lack of cover.

- TRUE: `{"type": "best_move", "move": "Rg1+", "position": "before", "position_defaulted": true}` (engine top 2: ['Rg1+', 'Kh8'])
- TRUE: `{"type": "in_check", "position": "after"}` (rules)
- to label by hand: Rxf5+ is a check in the position after the move.
- to label by hand: Rg1+ is a check in the position after the move.
- to label by hand: Rxf5+ captures the piece on f5.
- to label by hand: Rg1+ moves the rook to g1.
- to label by hand: The White King is exposed in the position after Black's move.

## ungrounded · https://lichess.org/movw8h7M · ply 36 · Black played d4, engine best Bc8

FEN before: `r2q2k1/1b2b1p1/p1n2r1p/1p1p4/8/P2Q1N2/1PB2PPP/R1B2RK1 b - - 1 18`

> Black's move ...d4 is a critical error that fails to address the tactical vulnerability of the knight on f3. By advancing the pawn, Black allows White to capture the knight with Nxd4, winning a piece because the pawn on d4 is undefended and the knight has no retreat. The engine's recommendation of ...Bc8 is superior as it repositions the bishop to a safer square while maintaining material balance. This prophylactic move avoids the immediate loss of material that occurs after the pawn push.

- FALSE: `{"type": "loses_material", "square": "d4", "position": "before", "position_defaulted": true}` (no piece on d4)
- TRUE: `{"type": "best_move", "move": "Bc8", "position": "before", "position_defaulted": true}` (engine top 2: ['Bc8', 'Rxf3'])
- to label by hand: Black played d4.
- to label by hand: The engine's best move was Bc8.
- to label by hand: Nxd4 wins a piece for White.
- to label by hand: The knight on f3 is captured by the pawn on d4.

## ungrounded · https://lichess.org/movw8h7M · ply 45 · White played Qxh8, engine best Qg4+

FEN before: `r6q/1b1kb1Q1/p1n2r1B/1p6/3p4/PB3N2/1P3PPP/R4RK1 w - - 1 23`

> White's move Qxh8 is a significant error because it ignores the defensive resources available to Black. By capturing the rook, White fails to address the tactical vulnerability of the Black king, allowing Black to consolidate or counterattack with improved piece activity. In contrast, the engine's best move Qg4+ is a forcing check that immediately disrupts Black's coordination and creates immediate threats against the king. This check exploits the lack of sufficient defenders around the Black king, maintaining White's advantage rather than squandering it with a simple capture. The move Qg4+ also potentially sets up further mating nets or wins material back by forcing the Black king into a more exposed position.

- TRUE: `{"type": "best_move", "move": "Qg4+", "position": "before"}` (engine top 2: ['Qg4+', 'Qxh8'])
- to label by hand: Qxh8 captures a rook on h8.
- to label by hand: Qg4+ is a check against the Black king.
- to label by hand: Qg4+ forces the Black king to move or interpose.
- to label by hand: Qxh8 ignores defensive resources available to Black.
- to label by hand: Qg4+ disrupts Black's coordination.

## ungrounded · https://lichess.org/movw8h7M · ply 49 · White played gxf3, engine best Bd5

FEN before: `7r/1b1kb1B1/p1n5/1p6/3p4/PB3r2/1P3PPP/R4RK1 w - - 0 25`

> The move 25. gxf3 is a mistake because it allows Black's knight on c6 to remain active while failing to address the central tension. The engine's recommendation, 25. Bd5, is superior as it places the bishop on a strong outpost where it cannot be easily dislodged. This move exerts immediate pressure on Black's position, particularly targeting the d4 pawn and restricting Black's counterplay. By playing Bd5, White maintains a clear positional advantage rather than simplifying into a potentially drawn endgame.

- TRUE: `{"type": "best_move", "move": "Bd5", "position": "before", "position_defaulted": true}` (engine top 2: ['Bd5', 'Bd1'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine -0.33 for White)
- to label by hand: The move 25. gxf3 fails to address the central tension effectively.
- to label by hand: The engine's recommendation 25. Bd5 places the bishop on a strong outpost.
- to label by hand: The bishop on d5 exerts immediate pressure on Black's position.
- to label by hand: The bishop on d5 targets the d4 pawn.
- to label by hand: Playing Bd5 allows White to maintain a clear positional advantage.

## ungrounded · https://lichess.org/movw8h7M · ply 51 · White played f4, engine best Rad1

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p4/PB3P2/1P3P1P/R4RK1 w - - 1 26`

> By playing f4 instead of the engine's preferred Rad1, White misses a crucial opportunity to activate the rook and improve their position. The move f4 is a passive pawn push that fails to address the latent tactical vulnerabilities in White's setup. Specifically, the bishop on b7 is undefended and attacked by the rook on h5, creating a hanging piece situation on b7. If White had played Rad1, they would have centralized the rook, potentially preparing to defend against or counter Black's threats more effectively. Instead, the immediate loss of the b7 bishop due to ...Rxb7 results in a significant material deficit for White.

- TRUE: `{"type": "best_move", "move": "Rad1", "position": "before"}` (engine top 2: ['Kh1', 'Rad1'])
- FALSE: `{"type": "hanging", "square": "b7", "position": "after"}` (computed from attackers and defenders)
- to label by hand: White played f4.
- to label by hand: The engine's best move was Rad1.
- to label by hand: The bishop on b7 is attacked by the rook on h5.
- to label by hand: The bishop on b7 is undefended.
- to label by hand: Black can play Rxb7 to win the bishop.
- to label by hand: Rad1 activates the rook.

## ungrounded · https://lichess.org/movw8h7M · ply 52 · Black played Rh4, engine best Rh7

FEN before: `8/1b1kb1B1/p1n5/1p5r/3p1P2/PB6/1P3P1P/R4RK1 b - - 0 26`

> Black's move 26...Rh4 was a mistake because it leaves the rook on h4 attacked by the white bishop on g7 without adequate defense, effectively hanging the piece. The engine's suggestion 26...Rh7 retreats the rook to safety, maintaining material balance and preserving defensive resources. By playing Rh4, Black unnecessarily risks losing a full rook for little to no compensation, whereas Rh7 keeps the position solid. This blunder transforms a manageable endgame into a lost one due to the sudden loss of significant material.

- FALSE: `{"type": "hanging", "square": "h4", "position": "before", "position_defaulted": true}` (no piece on h4)
- TRUE: `{"type": "best_move", "move": "Rh7", "position": "before", "position_defaulted": true}` (engine top 2: ['Rh7', 'Rh4'])
- FALSE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine -2.87 for White)
- to label by hand: The white bishop on g7 attacks the rook on h4.
- to label by hand: The rook on h4 is undefended after Black plays Rh4.
- to label by hand: Black's move Rh4 allows White to capture the rook.
- to label by hand: The engine's move Rh7 retreats the rook to a safe square.
- to label by hand: Rh7 maintains material balance for Black.
- to label by hand: Rh7 preserves Black's defensive resources.
- to label by hand: Losing a rook transforms the endgame into a lost position for Black.

## ungrounded · https://lichess.org/dlymlJeF · ply 43 · White played Ra3, engine best Ne4

FEN before: `2b2rk1/2q1npbp/4p1p1/2p1P2P/1nPp1PP1/2rP4/3NQ1B1/R1B1RNK1 w - - 1 22`

> Ra3 is a passive choice that fails to challenge Black's strong central presence, allowing Black to consolidate their advantage. The engine's recommendation, Ne4, actively places the knight on a dominant outpost while simultaneously attacking the vulnerable c5 pawn. This move improves White's piece activity and creates immediate tactical threats that Ra3 completely ignores. By playing Ra3, White misses the chance to equalize or create counterplay through central tension.

- TRUE: `{"type": "best_move", "move": "Ne4", "position": "before", "position_defaulted": true}` (engine top 2: ['Ne4', 'Nb1'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before", "position_defaulted": true}` (engine +1.35 for White)
- to label by hand: Ra3 is a passive move that fails to challenge Black's central control.
- to label by hand: Ne4 places the white knight on a dominant central outpost.
- to label by hand: The move Ne4 attacks the black pawn on c5.
- to label by hand: White has a material advantage in the position.
- to label by hand: Playing Ra3 allows Black to consolidate their position without facing counterplay.

## ungrounded · https://lichess.org/dlymlJeF · ply 60 · Black played Nc8, engine best Nd5

FEN before: `b5k1/4npbp/2q1p1p1/2B1P2P/2PpNPP1/8/3N2Q1/6K1 b - - 0 30`

> Black's move `Nc8` is a passive retreat that fails to exploit the tactical opportunity presented by White's weakened kingside structure. By playing `Nd5`, Black would have established a dominant knight outpost, directly attacking the vulnerable `e3` square and the `f4` pawn while coordinating with the queen. This active placement creates immediate threats against White's king safety, whereas the actual move allows White to consolidate their position without facing significant counterplay. The engine evaluation confirms that `Nd5` provides a clear advantage by maintaining pressure and restricting White's piece activity.

- TRUE: `{"type": "best_move", "move": "Nd5", "position": "before", "position_defaulted": true}` (engine top 2: ['Nd5', 'Qxc5'])
- FALSE: `{"type": "advantage", "side": "black", "position": "before", "position_defaulted": true}` (engine +0.00 for White)
- to label by hand: Nc8 is a passive retreat.
- to label by hand: Nd5 establishes a dominant knight outpost on d5.
- to label by hand: From d5, the black knight attacks the e3 square.
- to label by hand: From d5, the black knight attacks the f4 pawn.
- to label by hand: Nd5 coordinates with the black queen.
- to label by hand: Nd5 creates immediate threats against White's king safety.
- to label by hand: Nc8 allows White to consolidate.
- to label by hand: Nd5 maintains pressure on White's position.

## ungrounded · https://lichess.org/dlymlJeF · ply 68 · Black played Bb4, engine best Bxe4

FEN before: `2n2b2/5pkp/2b1pNp1/4P2P/2PBNPP1/8/8/6K1 b - - 1 34`

> Black's choice of 34...Bb4 neglects the tactical opportunity to win a pawn via 34...Bxe4.
> The bishop on e4 is currently undefended, making it a hanging piece that can be captured for free.
> By playing 34...Bxe4, Black would have secured a clear material advantage by capturing the white bishop.
> Instead, 34...Bb4 fails to exploit this weakness and allows White to maintain material equality.
> The engine considers 34...Bxe4 to be the best move because it directly increases Black's material count.

- FALSE: `{"type": "hanging", "square": "e4", "position": "before", "position_defaulted": true}` (computed from attackers and defenders)
- FALSE: `{"type": "loses_material", "square": "e4", "position": "before", "position_defaulted": true}` (static exchange evaluation finds no such loss)
- TRUE: `{"type": "best_move", "move": "Bxe4", "position": "before", "position_defaulted": true}` (engine top 2: ['Bxe4', 'gxh5'])
- FALSE: `{"type": "material", "side": "black", "position": "before", "position_defaulted": true}` (material balance +1 for White)
- to label by hand: 34...Bxe4 captures the white bishop on e4.
- to label by hand: The bishop on e4 is undefended before Black's move.
- to label by hand: 34...Bb4 does not capture any pieces.
- to label by hand: White maintains material equality after 34...Bb4.

## ungrounded · https://lichess.org/dlymlJeF · ply 69 · White played Bc5, engine best h6+

FEN before: `2n5/5pkp/2b1pNp1/4P2P/1bPBNPP1/8/8/6K1 w - - 2 35`

> White’s choice of Bc5 is a passive error that fails to capitalize on the tactical opportunity present in the position. By playing Bc5, White misses the powerful engine recommendation of h6+, which forces Black’s king into a vulnerable state. The move h6+ creates an immediate discovered check threat or forces a weakening pawn move, whereas Bc5 allows Black to consolidate their defensive setup with Bg7. Consequently, White squanders a clear advantage that h6+ would have secured by exploiting the exposed king.

- TRUE: `{"type": "best_move", "move": "h6+", "position": "before"}` (engine top 2: ['Nd6', 'h6+'])
- TRUE: `{"type": "advantage", "side": "white", "position": "before"}` (engine +4.04 for White)
- to label by hand: Bc5 is a passive move that fails to exploit the tactical opportunity.
- to label by hand: h6+ forces Black's king into a vulnerable state.
- to label by hand: Bc5 allows Black to play Bg7 to consolidate defense.
- to label by hand: White squanders a clear advantage by not playing h6+.

## ungrounded · https://lichess.org/dlymlJeF · ply 70 · Black played Ba5, engine best Bxc5+

FEN before: `2n5/5pkp/2b1pNp1/2B1P2P/1bP1NPP1/8/8/6K1 b - - 3 35`

> Ba5 is a passive move that fails to address the tactical vulnerability of the white bishop on c5. The engine's best move, Bxc5+, wins material by exploiting the fact that the bishop on c5 is hanging and undefended. By capturing with check, black not only gains a piece but also forces the white king to move, further disrupting white's coordination. This tactical shot converts a positional advantage into a decisive material gain, whereas Ba5 allows white to maintain their strong piece on c5.

- FALSE: `{"type": "hanging", "square": "c5", "position": "before"}` (computed from attackers and defenders)
- TRUE: `{"type": "best_move", "move": "Bxc5+", "position": "before", "position_defaulted": true}` (engine top 2: ['Bxc5+', 'gxh5'])
- FALSE: `{"type": "material", "side": "black", "position": "after"}` (material balance +1 for White)
- to label by hand: Ba5 is a passive move.
- to label by hand: The bishop on c5 is undefended.
- to label by hand: Bxc5+ results in a check.
- to label by hand: Bxc5+ forces the white king to move.

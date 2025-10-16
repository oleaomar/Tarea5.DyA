def descifrar_fuerza_bruta(texto_ci):
    alfabeto = "abcdefghijklmnñopqrstuvwxyz ,."
    longitud = len(alfabeto)

    print("Alfabeto:", alfabeto)
    print("=" * 80)

    for clave in range(longitud):
        texto_descifrado = ""

        for caracter in texto_ci:
            if caracter in alfabeto:
                pos_actual = alfabeto.index(caracter)
                pos_nueva = (pos_actual - clave) % longitud
                texto_descifrado += alfabeto[pos_nueva]
            else:
                texto_descifrado += caracter


        print(f"INTENTO {clave:2d}: {texto_descifrado}")
        print()

texto_ci = "l.ziu,mf .fzmk,wzilwgfqw mfai kwukmsw flw,wfifsif.upamz plilflmf .fik,.isfm k.lwfmufmsfk.isfmsfiñ.psiftmcpkiuifdfmsfkwulwzfiulpuwgfk.isfiamfjpkmnisigfxzw,mñmufmsflm xspmñ.mflmsftixiflmfitmzpkifsi,puigflm lmfsifnzwu,mzifuwz,mflmftmcpkwfoi ,ifmsfkijwflmfowzuw gfxsi tiulwfsif.upnpkikpwuflmfsw fpjmzwitmzpkiuw gfu.m ,zwfkwu,pumu,mfu.mawfdfiu,pñ.wgfxzmlm ,puilwfifkwu,mumzf.uifzieify.pu,igfsifzieifkw tpkigfmufsifk.isf mfn.ulpziufsi flp xmz i fdf mfkwu .tizifsif.uplilh"

descifrar_fuerza_bruta(texto_ci)
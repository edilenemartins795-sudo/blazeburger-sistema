# Dados de Custo Base (R$)
$ingredientes = @{
    carne_kg = 22.0
    pao = 1.40
    queijo_kg = 40.0
    bacon_kg = 40.0
    cheddar_1200g = 30.0
    batata_norm_2kg = 30.0
    batata_crin_2kg = 40.0
    alface_maco = 4.0
    tomate_kg = 14.0
    cebola_kg = 9.0
    molho_L = 10.0
    ketchup_1500ml = 25.0
    potinho = 0.12
    saco = 1.05 # Media
    caixinha = 1.20
    refri_lata = 4.0
    refri_1L = 8.0
}

# Funções de custo
function CustoBurger($carneG, $queijoG, $baconG, $cebolaG, $tomateG, $alfaceG, $cheddarG) {
    return ($carneG/1000 * $ingredientes.carne_kg) +
           $ingredientes.pao +
           ($queijoG/1000 * $ingredientes.queijo_kg) +
           ($baconG/1000 * $ingredientes.bacon_kg) +
           ($cebolaG/1000 * $ingredientes.cebola_kg) +
           ($tomateG/1000 * $ingredientes.tomate_kg) +
           ($alfaceG/10 * $ingredientes.alface_maco) + # Assumindo 10 hamburgueres/maco
           ($cheddarG/1200 * $ingredientes.cheddar_1200g) +
           (30/1000 * $ingredientes.molho_L) +
           (30/1500 * $ingredientes.ketchup_1500ml) +
           (2 * $ingredientes.potinho) +
           $ingredientes.saco
}

# Fichas Tecnicas (Custo de Ingredientes + Embalagem)
$fichas = @{
    "Clássico" = CustoBurger 120 25 0 20 50 1 0
    "Caramelizado" = CustoBurger 120 25 0 100 50 1 0 # 100g cebola
    "Bacon com cheddar" = CustoBurger 120 25 40 0 50 1 50
    "Smash duplo" = CustoBurger 100 25 0 20 0 0 50 # 2x50g smash
    "Especial caramelizado" = CustoBurger 120 25 0 100 50 1 0 # Premium + cebola
    "Especial bacon com cheddar" = CustoBurger 120 25 40 0 50 1 50
    "Smash especial triplo" = CustoBurger 150 25 40 20 0 0 50 # 3x50g smash
}

# Imprimir resultados formatados
foreach ($nome in $fichas.Keys) {
    Write-Host "$nome: R$ $($fichas[$nome].ToString('N2'))"
}

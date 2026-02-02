import pandas as pd
import numpy as np 

# ==========================================
# 1. CARREGAR BALANCETE (balance_sheet.csv)
# ==========================================
print("--- 1. A ler Balancete ---")
try:
    tb = pd.read_csv("balance_sheet.csv", encoding='utf-8')
    
    if len(tb.columns) < 2:
        print("⚠️ Separador ';' detetado. A reajustar...")
        tb = pd.read_csv("balance_sheet.csv", sep=';', encoding='utf-8')

except UnicodeDecodeError:
    print("⚠️ Encoding Windows detetado...")
    tb = pd.read_csv("balance_sheet.csv", sep=';', encoding='latin1')

except FileNotFoundError:
    print("❌ ERRO FATAL: Ficheiro 'balance_sheet.csv' não encontrado.")
    exit()
except Exception as e:
    print(f"❌ ERRO ao ler CSV: {e}")
    exit()

tb.columns = tb.columns.str.strip()

# Verifica se as colunas existem
if 'Account Code' not in tb.columns:
    print("❌ ERRO: Coluna 'Account Code' não encontrada.")
    print(f"   Colunas detetadas: {list(tb.columns)}")
    exit()
print(f"✅ Colunas encontradas: {list(tb.columns)}")


# ==========================================
# NOVO BLOCO: LIMPEZA DE NÚMEROS (CRÍTICO)
# ==========================================
print("--- A limpar números (Formato PT -> US) ---")

cols_to_clean = ['Debit', 'Credit']

for col in cols_to_clean:
    if col in tb.columns:
        # 1. Converter para texto primeiro para podermos manipular
        tb[col] = tb[col].astype(str)
        
        # 2. Remover símbolo do Euro e espaços
        tb[col] = tb[col].str.replace('€', '', regex=False)
        tb[col] = tb[col].str.replace(' ', '', regex=False)
        
        # 3. Remover pontos de milhar (Ex: 1.500,00 -> 1500,00)
        # ATENÇÃO: Se o teu Excel usa ponto para decimais, apaga esta linha
        tb[col] = tb[col].str.replace('.', '', regex=False)
        
        # 4. Substituir vírgula por ponto (Ex: 1500,00 -> 1500.00)
        tb[col] = tb[col].str.replace(',', '.', regex=False)
        
        # 5. Converter finalmente para Número (Float)
        tb[col] = pd.to_numeric(tb[col], errors='coerce').fillna(0)

print("✅ Números convertidos com sucesso.")


# ==========================================
# 2. CARREGAR MAPPING (map.xlsx)
# ==========================================
print("\n--- 2. A ler Mapping ---")
try:
    mapping = pd.read_excel("map.xlsx")
    mapping.columns = mapping.columns.str.strip()
    
    if 'Account Code' not in mapping.columns or 'Report_Category' not in mapping.columns:
        print("❌ ERRO: Colunas chave em falta no map.xlsx.")
        exit()
    print("✅ Mapping carregado.")
    
except FileNotFoundError:
    print("❌ ERRO: Ficheiro 'map.xlsx' não encontrado.")
    exit()
except Exception as e:
    print(f"❌ ERRO ao ler map.xlsx: {e}")
    exit()


# ==========================================
# 3. PROCESSAMENTO DE DADOS
# ==========================================
print("\n--- 3. A processar dados ---")

tb = tb[tb['Account Code'].notna()] 
tb = tb[(tb['Debit'] != 0) | (tb['Credit'] != 0)] 

tb['Saldo'] = tb['Debit'] - tb['Credit']

mapping['Account Code'] = mapping['Account Code'].astype(str).str.strip()
tb['Account Code'] = tb['Account Code'].astype(str).str.strip()
tb['Account Code'] = tb['Account Code'].str.replace(r'\.0$', '', regex=True)
mapping['Account Code'] = mapping['Account Code'].str.replace(r'\.0$', '', regex=True)
    
merged = pd.merge(tb, mapping, on='Account Code', how='left')
print("✅ Cruzamento concluído.")

unmapped = merged[merged['Report_Category'].isnull()]
if not unmapped.empty:
    print("⚠️ AVISO: Contas sem mapeamento detetadas.")
    print(unmapped[['Account Code']].head())
else:
    print("✅ Todas as contas mapeadas.")


# ==========================================
# 4. VALIDAÇÃO FINANCEIRA
# ==========================================
print("\n--- 4. Auditoria Automática ---")
merged['Report_Type'] = merged['Report_Type'].fillna('N/A')

total_balance = merged['Saldo'].sum()

print(f"   Diferença de Controlo (Deve ser 0): {total_balance:.4f}")

if abs(total_balance) < 0.05: # Margem de erro de 5 cêntimos
    print("✅ SUCESSO: O Balancete bate certo.")
else:
    print(f"❌ ERRO CRÍTICO: O Balancete não fecha! Diferença: {total_balance}")


merged.fillna('', inplace=True)

# 1. Garantir que a coluna 'Sign' existe
if 'Sign' not in merged.columns:
    if 'Sinal_Visual' in merged.columns:
        # Se vier do Excel PT, renomeia para Sign
        merged.rename(columns={'Sinal_Visual': 'Sign'}, inplace=True)
    else:
        # Se não existir de todo, cria uma coluna de 1s (segurança)
        print("⚠️ Aviso: Coluna de sinal não encontrada. A criar padrão (1).")
        merged['Sign'] = 1

# 2. Definir colunas a exportar (TEM DE TER 'Sign')
cols_to_export = ['Account Code', 'Account Name', 'Report_Category', 'Report_Type', 'Saldo', 'Sign', 'Order_ID']

# 3. Exportar
if all(col in merged.columns for col in cols_to_export):
    merged_final = merged[cols_to_export]
    merged_final.to_csv("financial_statements.csv", index=False, encoding='utf-8')
    print("\n✅ Ficheiro 'financial_statements.csv' criado COM a coluna 'Sign'!")
else:
    print("\n❌ Erro: Colunas em falta.")
    print(f"Colunas que tens: {list(merged.columns)}")
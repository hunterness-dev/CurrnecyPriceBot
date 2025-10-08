from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# This will be imported from API module later
# from currency_api import get_currency_price

# List of available currencies
CURRENCIES = {
    # Cryptocurrencies
    'BTC': 'Bitcoin',
    'ETH': 'Ethereum',
    'BNB': 'Binance Coin',
    'XRP': 'Ripple',
    'ADA': 'Cardano',
    'DOGE': 'Dogecoin',
    'SOL': 'Solana',
    'DOT': 'Polkadot',
    'MATIC': 'Polygon',
    'LINK': 'Chainlink',
    'UNI': 'Uniswap',
    'AVAX': 'Avalanche',
    'LTC': 'Litecoin',
    'SHIB': 'Shiba Inu',
    'TRX': 'Tron',
    'XLM': 'Stellar',
    'ATOM': 'Cosmos',
    'VET': 'VeChain',
    'ALGO': 'Algorand',
    'ICP': 'Internet Computer',
    'FIL': 'Filecoin',
    'THETA': 'Theta Network',
    'XMR': 'Monero',
    'AAVE': 'Aave',
    'EOS': 'EOS',
    
    # Fiat Currencies
    'USD': 'US Dollar',
    'EUR': 'Euro',
    'GBP': 'British Pound',
    'JPY': 'Japanese Yen',
    'AUD': 'Australian Dollar',
    'CAD': 'Canadian Dollar',
    'CHF': 'Swiss Franc',
    'CNY': 'Chinese Yuan',
    'INR': 'Indian Rupee',
    'TRY': 'Turkish Lira',
    'RUB': 'Russian Ruble',
    'KRW': 'South Korean Won',
    'SGD': 'Singapore Dollar',
    'NZD': 'New Zealand Dollar',
    'AED': 'UAE Dirham',
    'BRL': 'Brazilian Real',
    'ZAR': 'South African Rand',
    'SAR': 'Saudi Riyal',
    'SEK': 'Swedish Krona',
    'MXN': 'Mexican Peso',
    'PLN': 'Polish Zloty',
    'THB': 'Thai Baht',
    'IDR': 'Indonesian Rupiah',
    'HKD': 'Hong Kong Dollar',
    'NOK': 'Norwegian Krone'
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    welcome_message = (
        "Welcome to the Currency Price Bot!\n\n"
        "Use /price to see currency prices\n"
        "Use /help for more information"
    )
    await update.message.reply_text(welcome_message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = (
        "Currency Price Bot Help\n\n"
        "Available commands:\n"
        "/start - Start the bot\n"
        "/price - Get currency prices\n"
        "/help - Show this help message\n\n"
        "To get a price:\n"
        "1. Use /price command\n"
        "2. Select a currency from the menu\n"
        "3. The current price will be displayed"
    )
    await update.message.reply_text(help_text)

def create_currency_keyboard() -> InlineKeyboardMarkup:
    """Create a keyboard with currency options."""
    keyboard = []
    
    # Add Cryptocurrencies header
    keyboard.append([InlineKeyboardButton("=== CRYPTOCURRENCIES ===", callback_data="header_crypto")])
    
    # Add cryptocurrency buttons
    crypto_list = list(CURRENCIES.items())[:13]  # First 13 items are crypto
    row = []
    for code, name in crypto_list:
        if len(row) == 3:  # 3 buttons per row
            keyboard.append(row)
            row = []
        row.append(InlineKeyboardButton(code, callback_data=f"currency_{code}"))
    if row:
        keyboard.append(row)
    
    # Add Fiat Currencies header
    keyboard.append([InlineKeyboardButton("=== FIAT CURRENCIES ===", callback_data="header_fiat")])
    
    # Add fiat currency buttons
    fiat_list = list(CURRENCIES.items())[13:]  # Remaining items are fiat
    row = []
    for code, name in fiat_list:
        if len(row) == 3:  # 3 buttons per row
            keyboard.append(row)
            row = []
        row.append(InlineKeyboardButton(code, callback_data=f"currency_{code}"))
    if row:
        keyboard.append(row)
    
    return InlineKeyboardMarkup(keyboard)

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show currency selection keyboard when /price is issued."""
    await update.message.reply_text(
        "Select a currency to get its price:",
        reply_markup=create_currency_keyboard()
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button presses from the currency keyboard."""
    query = update.callback_query
    
    # Handle section headers (do nothing when clicked)
    if query.data.startswith("header_"):
        await query.answer("Section header")
        return
        
    await query.answer()  # Remove loading animation
    
    # Extract currency code from callback data
    currency = query.data.split('_')[1]

    # For now we'll just show a placeholder message
    message = (
        f"Getting price for {currency} ({CURRENCIES[currency]})\n\n"
        f"⟳ Loading price data...\n\n"
        f"API call will be implemented later\n"
        f"Use /price to select another currency"
    )
    await query.edit_message_text(message)

def main() -> None:
    """Start the bot."""
    try:
        from config import BOT_TOKEN
        print("Successfully loaded bot token")
        if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
            print("Error: Please set your bot token in config.py")
            return
    except ImportError:
        print("Error: Make sure to create config.py with your BOT_TOKEN!")
        return
    except Exception as e:
        print(f"Error loading config: {e}")
        return

    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("price", price))
    
    # Add callback query handler for button presses
    application.add_handler(CallbackQueryHandler(button_callback))

    # Start the bot
    print("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()

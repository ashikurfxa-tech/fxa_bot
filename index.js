// index.js
require('dotenv').config();
const { Telegraf, Markup } = require('telegraf');
const bot = new Telegraf(process.env.BOT_TOKEN);

// --- Configuration ---
const CHANNEL_1 = "https://t.me/FXA_DARK";
const CHANNEL_2 = "https://t.me/FXA_OFFICIAL";
const SUPPORT_CHAT = "@FXA_DARK_SUPPORT";

// Global storage for user status (In-memory for now)
const userStatus = {};

// --- Keyboards ---

// 1. Start/Join Channels Keyboard
const getStartKeyboard = () => {
 return Markup.inlineKeyboard([
 [
 Markup.button.url('Join Channel 1', CHANNEL_1),
 Markup.button.url('Join Channel 2', CHANNEL_2),
 ],
 [
 Markup.button.callback('✅ Verify', 'verify'),
 ],
 ]);
};

// 2. Main Menu Keyboard
const getMainMenuKeyboard = () => {
 return Markup.inlineKeyboard([
 [
 Markup.button.callback('📧 Gmail Info', 'menu_gmail'),
 Markup.button.callback('📱 Number Info', 'menu_number'),
 Markup.button.callback('💬 SMS Test', 'menu_sms'),
 ],
 [
 Markup.button.callback('📞 Call Test', 'menu_call'),
 Markup.button.callback('📷 Camera Security', 'menu_camera'),
 Markup.button.callback('💰 My Balance', 'menu_balance'),
 ],
 [
 Markup.button.callback('🎁 Refer & Earn', 'menu_refer'),
 Markup.button.callback('🚀 Telegram Bonus', 'menu_telegram'),
 Markup.button.callback('👤 My Profile', 'menu_profile'),
 ],
 [
 Markup.button.callback('📊 Usage History', 'menu_history'),
 Markup.button.callback('🆘 Help & Support', 'menu_help'),
 Markup.button.callback('⚙️ Settings', 'menu_settings'),
 ],
 ]);
};

// Helper to force refresh main menu
const forceMainMenu = (ctx) => {
 ctx.reply('🔥 FXA DARK — MAIN MENU 🔥', {
 parse_mode: 'HTML',
 reply_markup: getMainMenuKeyboard(),
 });
};

// --- Handlers (Services) ---

const handleSMS = async (ctx) => {
 const key = process.env.SMS_API_KEY || "demo_key";
 const url = process.env.SMS_API_URL || "https://api.smsprovider.com/send";
 
 // Simulate API call
 try {
 // In a real app: await axios.get(url, { params: { key } });
 ctx.reply(`✅ SMS Test Successful! Key: ${key}`);
 } catch (e) {
 ctx.reply('❌ SMS Test Failed.');
 }
};

const handleCall = async (ctx) => {
 ctx.reply('📞 Call Test initiated! Check your phone.');
};

const handleCamera = async (ctx) => {
 ctx.reply('📷 Scanning camera security... (Demo Mode)');
};

const handleBalance = async (ctx) => {
 ctx.reply('💰 Payment system coming soon.\n\nPlease contact support to top up.');
};

const handleGmail = async (ctx) => {
 ctx.reply('📧 Please provide the Gmail ID you want to analyze.');
};

const handleNumber = async (ctx) => {
 ctx.reply('📱 Please provide the phone number (with country code).');
};

const handleRefer = async (ctx) => {
 ctx.reply(`🎁 Your referral link is:\n${ctx.state.user?.id ? `https://t.me/FXA_DARK?start=${ctx.state.user.id}`: 'https://t.me/FXA_DARK'}`);
};

// --- Callback Query Handlers ---

bot.start((ctx) => {
 const userId = ctx.from.id;
 
 if (!userStatus[userId]) {
 userStatus[userId] = 'awaiting_join';
 }

 if (userStatus[userId] === 'awaiting_join') {
 ctx.reply(
 '🔥 FXA DARK — MAIN MENU 🔥\n\nPlease join both official channels to verify your account:',
 getStartKeyboard()
 );
 } else if (userStatus[userId] === 'verified') {
 ctx.reply(
 '🔥 FXA DARK — MAIN MENU 🔥\n\nWelcome back! Here is your main menu:',
 getMainMenuKeyboard()
 );
 }
});

bot.action('verify', (ctx) => {
 ctx.answerCbQuery();
 // Simulated verification logic
 // In production: Use ctx.telegram.getChatMember(channelId, ctx.from.id) to check
 userStatus[ctx.from.id] = 'verified';
 
 ctx.editMessageText(
 '✅ Verification Successful!\n\nYou have access to all features.',
 getMainMenuKeyboard()
 );
});

bot.action(/^menu_(.*)$/, async (ctx) => {
 ctx.answerCbQuery();

 // Check verification status
 if (userStatus[ctx.from.id] !== 'verified') {
 ctx.editMessageText(
 '⚠️ Please verify your account first by joining the channels.',
 getStartKeyboard()
 );
 return;
 }

 const data = ctx.match[1];

 switch (data) {
 case 'sms':
 await handleSMS(ctx);
 break;
 case 'call':
 await handleCall(ctx);
 break;
 case 'camera':
 await handleCamera(ctx);
 break;
 case 'balance':
 await handleBalance(ctx);
 break;
 case 'gmail':
 await handleGmail(ctx);
 break;
 case 'number':
 await handleNumber(ctx);
 break;
 case 'refer':
 await handleRefer(ctx);
 break;
 case 'telegram':
 ctx.editMessageText('🚀 Telegram Bonus: Use code FXA2026 for 50% bonus!');
 break;
 case 'profile':
 ctx.editMessageText(
 `👤 My Profile\n\nID: ${ctx.from.id}\nUsername: ${ctx.from.username || 'None'}\nBalance: Temp`
 );
 break;
 case 'history':
 ctx.editMessageText(
 '📊 Usage History\n\n1. SMS Test - Today at 10:00 AM\n2. Number Info - Yesterday at 5:30 PM'
 );
 break;
 case 'help':
 ctx.editMessageText(
 `🆘 Help & Support\n\nContact: ${SUPPORT_CHAT}\n\nFor issues, contact support.`
 );
 break;
 case 'settings':
 ctx.editMessageText(
 '⚙️ Settings\n\nLanguage: Bengali (বাংলা)\nCurrency: USD ($)'
 );
 break;
 case 'main':
 forceMainMenu(ctx);
 break;
 default:
 ctx.reply('Command not found.');
 }
});

// Run Bot
bot.launch().then(() => {
 console.log('Bot is running...');
}).catch((err) => {
 console.error('Error launching bot:', err);
});

// Enable graceful stop
process.once('SIGINT', () => bot.stop('SIGINT'));
process.once('SIGTERM', () => bot.stop('SIGTERM'));

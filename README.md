# AuraWealth — Premium Home Expense Tracker

AuraWealth is a state-of-the-art, fully responsive, and highly interactive Home Expense Tracker designed with high-end dark aesthetics, smooth glassmorphism, dynamic data visualizations, and robust local persistence.

## 🚀 How to Run the App

AuraWealth is built as a self-contained Single-Page Application (SPA) using React, Recharts, and Tailwind CSS. It runs entirely in the browser without requiring any complex setup or installation.

### Option 1: Double-Click (Easiest)
Simply navigate to your project directory and double-click `index.html` to open it in your preferred browser:
📁 **Path**: `C:\Users\sanvi\.gemini\antigravity\scratch\home-expense-tracker\index.html`

### Option 2: Live Server (VS Code Extension)
If you are using Visual Studio Code:
1. Open the `home-expense-tracker` folder in VS Code.
2. Install the **Live Server** extension.
3. Click **Go Live** in the bottom-right corner of the window.

### Option 3: Python Local Web Server
If you have Python installed, open PowerShell or Command Prompt in the project folder and run:
```powershell
python -m http.server 8000
```
Then, open your browser and navigate to:
🌐 **URL**: [http://localhost:8000](http://localhost:8000)

---

## 💎 Features Checklist

AuraWealth comes fully equipped with 10 core modules:

- [x] **🏠 Dashboard**: Displays total income, expense, net savings, savings rate, financial health gauge, weekly burn chart, and a 7-day strip.
- [x] **➕ Add Entry**: Premium modal form with support for income/expense toggle, 13 expense categories, recurring toggles, custom tags, and payment methods.
- [x] **📊 Weekly Analysis**: Day-by-day grouped comparison of current vs. previous week spending, and week-over-week trends.
- [x] **📈 Monthly Analysis**: Dynamic Recharts distributions (donut category spends, cumulative savings area trend, income vs. expense grouped bars, and a 28-day calendar intensity heatmap).
- [x] **🎯 Budget Manager**: Individual category limits, real-time warning indicators for near/exceeded thresholds, rollover budget carryover from previous months, and smart budget advice cards.
- [x] **📝 Transactions History**: Rich spreadsheet layout with searchable notes/tags, filterable by type and category, sorting (newest, oldest, highest/lowest amount), and edit/delete triggers.
- [x] **🏆 Savings Goals**: Custom goal creation with progress metrics, daily saving velocity calculators, and fast savings increment tools (+100, +500).
- [x] **💡 Smart Ideas**: A dynamic advice engine that audits your spending behavior (Food, Subscriptions, Savings Rate, Rollover surplus) and serves personalized insights.
- [x] **📄 Reports**: Monthly comparison grid comparing periodic revenue/spent margins, CSV spreadsheet downloader, and JSON database backup/restore.
- [x] **⚙️ Global Settings**: Customize the currency symbol (`$`, `€`, `£`, `₹`), choose between 4 gorgeous designer themes (Midnight Purple, Forest Emerald, Rose Gold, Premium Dark), toggle rollover behavior, reload premium mock datasets, or hard-reset all data.

---

## 🎨 Technology Stack
- **Library**: React 18 (loaded via CDN)
- **Charts**: Recharts (loaded via CDN)
- **Styling**: Tailwind CSS (Tailwind Play CDN for dynamic runtime style compilation)
- **Fonts**: Google Fonts (Inter & Outfit)
- **State & Persistence**: `localStorage` auto-synchronization for seamless session persistence.

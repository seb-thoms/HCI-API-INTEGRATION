# Claude API Test Application

Welcome to this test application for **Claude API integration**.

---

## Pre-requisites

1. Go to the `utils` folder  
2. Create a `.env` file  
3. Get your Anthropic API Key from [Anthropic Dashboard](https://console.anthropic.com/dashboard)  
4. Add the following line to your `.env` file:

   ```bash
   ANTHROPIC_API_KEY=<YOUR_API_KEY_FROM_ABOVE>

## To Run
From the root folder, execute the following commands:

    ```bash
    pip install -r requirements.txt
    python start_app.py

The app will wait for your input prompt.
Type in your prompt, press Enter, and wait for the output.

## Reflection
I first tried with the OpenAI API, but realized I didn't have API credits there. Then I remembered I had bought some credits from Anthropic for a project I worked on during the summer, so I switched to Anthropic.
What amazes me is how affordable the credits actually are. The companies do try to make them accessible to everyone, but as developers, we still need to consider the cost of running each prompt, both in terms of money, energy, and environmental impact.
The development itself was fairly straightforward, especially since I already had experience working on similar API integration projects.
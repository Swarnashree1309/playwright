const { test } = require('@playwright/test');
test('day 1', async({page}) => {
    await page.goto('https://example.com');
    console.log(await page.title());
    await page.screenshot({path: 'day1.png'});
});
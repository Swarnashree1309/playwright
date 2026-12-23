const { test,expect} = require('@playwright/test');
test('forms', async({page})=>{
    await page.goto('https://the-internet.herokuapp.com/checkboxes');
    const boxes= page.getByRole('checkbox');
    await boxes.first().check()
    await expect(boxes.first()).toBeChecked();
    await boxes.last().uncheck();
    await expect(boxes.last()).not.toBeChecked();
});
test('dropdown', async({page})=>{
    await page.goto('https://the-internet.herokuapp.com/dropdown');
    await page.locator('#dropdown').selectOption('Option 2');
    await expect(page.locator('#dropdown')).toHaveValue('2');
});

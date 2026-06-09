using System;
using System.Text;

public class MortgageTest
{
    private static IWebDriver driver = new ChromeDriver();

    public void Test_Good_Login()
    {
            driver.Navigate().GoToUrl("https://www.yourlearningpal.com/login");
            driver.FindElement(By.Id("txtUser")).Click();
            driver.FindElement(By.Id("txtUser")).Clear();
            driver.FindElement(By.Id("txtUser")).SendKeys("test1");
            driver.FindElement(By.Id("txtPassword")).Click();
            driver.FindElement(By.Id("txtPassword")).Clear();
            driver.FindElement(By.Id("txtPassword")).SendKeys("Test12456");
            driver.FindElement(By.XPath("//button[@type='submit']")).Click();
            try
            {
                Assert.AreEqual("https://www.yourlearningpal.com/dashboard/enrolled", driver.Url);
            }
            catch (Exception e)
            {
                verificationErrors.Append(e.Message);
            }
    }

    public void Test_Bad_Login()
    {
            driver.Navigate().GoToUrl("https://www.yourlearningpal.com/login");
            driver.FindElement(By.Id("txtUser")).Click();
            driver.FindElement(By.Id("txtUser")).Clear();
            driver.FindElement(By.Id("txtUser")).SendKeys("test1");
            driver.FindElement(By.Id("txtPassword")).Click();
            driver.FindElement(By.Id("txtPassword")).Clear();
            driver.FindElement(By.Id("txtPassword")).SendKeys("test1234");
            driver.FindElement(By.Id("txtPassword")).SendKeys(Keys.Enter);
            try
            {
                Assert.IsTrue(IsElementPresent(By.Id("lblMessage")));
            }
            catch (Exception e)
            {
                verificationErrors.Append(e.Message);
            }
    }
}
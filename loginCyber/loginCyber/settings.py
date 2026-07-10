SPIDER_MODULES=["loginCyber.spiders"]
NEWSPIDER_MODULE="loginCyber.spiders"
ROBOTSTXT_OBEY=False
DEFAULT_REQUEST_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Chrome/125.0.0.0)",
    "Accept-Language": "pt-PT,pt;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
DOWNLOAD_HANDLERS={
    "http":"scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https":"scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}
TWISTED_REACTOR="twisted.internet.asyncioreactor.AsyncioSelectorReactor"
PLAYWRIGHT_BROWSER_TYPE="chromium"
PLAYWRIGHT_LAUNCH_OPTIONS={
    "headless":False,
    "timeout":30000,
}
ITEM_PIPELINES={
    #"loginCyber.pipelines.MariaDBPipeline":300
}
PLAYWRIGHT_DEFAULT_NAVIGATION_TIMEOUT = 60000
FEEDS={
    "conta.json":{"format":"json","encoding":"utf8","indent": 2,"overwrite": True}
}

from typing import Pattern

from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.icon import Icon
from elements.text import Text
from elements.button import Button


class SidebarListItemComponent(BaseComponent):
    def __init__(self, page: Page, identifier: str):
        super().__init__(page)

        self.identifier = identifier

        self.icon = Icon(
            page,
            '{identifier}-drawer-list-item-icon',
            'Sidebar'
            )
        self.title = Text(
            page,
            '{identifier}-drawer-list-item-title-text',
            'Sidebar'
            )
        self.button = Button(
            page,
            '{identifier}-drawer-list-item-button',
            'Sidebar'
            )

    def check_visible(self, title: str):
        self.icon.check_visible(identifier=self.identifier)

        self.title.check_visible(identifier=self.identifier)
        self.title.check_have_text(title, identifier=self.identifier)

        self.button.check_visible(identifier=self.identifier)

    def navigate(self, expected_url: Pattern[str]):
        self.button.click(identifier=self.identifier)
        self.check_current_url(expected_url)
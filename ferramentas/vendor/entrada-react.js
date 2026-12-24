// O que o código da pessoa pode importar dentro da prévia. Tudo sai deste pacote; nada é baixado de fora.
import * as React from 'react';
import * as ReactDOM from 'react-dom';
import * as ReactDOMClient from 'react-dom/client';
import * as jsx from 'react/jsx-runtime';
import * as RTL from '@testing-library/react/pure';
import userEvent from '@testing-library/user-event';
import * as jestDom from '@testing-library/jest-dom/matchers';

globalThis.OFICINA_REACT = { modulos: { react: React, 'react-dom': ReactDOM, 'react-dom/client': ReactDOMClient, 'react/jsx-runtime': jsx, '@testing-library/react': RTL, '@testing-library/user-event': { default: userEvent, userEvent, __esModule: true } }, jestDom };

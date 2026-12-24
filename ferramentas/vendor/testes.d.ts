// Os tipos do que os testes do jogo oferecem: um recorte do Vitest, com os matchers do jest-dom.
declare module 'vitest' {
  type Corpo = () => void | Promise<void>;
  export function test(name: string, fn: Corpo): void;
  export namespace test { function each<T>(cases: readonly T[]): (name: string, fn: (c: T) => void | Promise<void>) => void; }
  export function it(name: string, fn: Corpo): void;
  export function describe(name: string, fn: () => void): void;
  export function beforeEach(fn: Corpo): void;
  export function afterEach(fn: Corpo): void;
  export interface Matchers<T> {
    not: Matchers<T>;
    resolves: Matchers<Awaited<T>>; rejects: Matchers<unknown>;
    toBe(expected: T): void; toEqual(expected: unknown): void; toStrictEqual(expected: unknown): void; toMatchObject(expected: object): void;
    toBeTruthy(): void; toBeFalsy(): void; toBeNull(): void; toBeUndefined(): void; toBeDefined(): void; toBeNaN(): void;
    toBeGreaterThan(n: number): void; toBeGreaterThanOrEqual(n: number): void; toBeLessThan(n: number): void; toBeLessThanOrEqual(n: number): void; toBeCloseTo(n: number, digits?: number): void;
    toContain(item: unknown): void; toContainEqual(item: unknown): void; toHaveLength(n: number): void; toHaveProperty(name: string, value?: unknown): void; toMatch(re: RegExp | string): void; toBeInstanceOf(c: Function): void;
    toThrow(error?: string | RegExp): void;
    toHaveBeenCalled(): void; toHaveBeenCalledTimes(n: number): void; toHaveBeenCalledWith(...args: unknown[]): void; toHaveBeenLastCalledWith(...args: unknown[]): void;
    toBeInTheDocument(): void; toBeVisible(): void; toBeDisabled(): void; toBeEnabled(): void; toBeChecked(): void; toBeInvalid(): void; toBeValid(): void; toBeRequired(): void; toHaveFocus(): void; toBeEmptyDOMElement(): void;
    toHaveTextContent(t: string | RegExp): void; toHaveValue(v: string | number | string[] | null): void; toHaveDisplayValue(v: string | RegExp): void; toHaveAttribute(n: string, v?: string): void; toHaveClass(...c: string[]): void;
    toHaveAccessibleName(n?: string | RegExp): void; toHaveAccessibleDescription(n?: string | RegExp): void;
  }
  export function expect<T>(value: T): Matchers<T>;
  export interface Mock<A extends unknown[] = any[], R = any> { (...args: A): R; mock: { calls: A[] }; mockReturnValue(v: R): this; mockResolvedValue(v: Awaited<R>): this; mockRejectedValue(e: unknown): this; mockImplementation(f: (...a: A) => R): this; }
  export const vi: { fn<A extends unknown[] = any[], R = any>(impl?: (...args: A) => R): Mock<A, R> };
}
declare module '@testing-library/react' {
  import type { ReactElement, ReactNode } from 'react';
  type Texto = string | RegExp;
  type OpcoesPapel = { name?: Texto; level?: number; checked?: boolean; pressed?: boolean; selected?: boolean; expanded?: boolean; hidden?: boolean };
  type Papel = 'alert' | 'button' | 'checkbox' | 'combobox' | 'dialog' | 'form' | 'group' | 'heading' | 'img' | 'link' | 'list' | 'listitem' | 'main' | 'navigation' | 'option' | 'progressbar' | 'radio' | 'region' | 'search' | 'searchbox' | 'spinbutton' | 'status' | 'switch' | 'table' | 'textbox' | (string & {});
  export interface Consultas<E extends HTMLElement = HTMLElement> {
    getByRole(role: Papel, options?: OpcoesPapel): E; getAllByRole(role: Papel, options?: OpcoesPapel): E[]; queryByRole(role: Papel, options?: OpcoesPapel): E | null; queryAllByRole(role: Papel, options?: OpcoesPapel): E[]; findByRole(role: Papel, options?: OpcoesPapel): Promise<E>; findAllByRole(role: Papel, options?: OpcoesPapel): Promise<E[]>;
    getByLabelText(t: Texto): E; queryByLabelText(t: Texto): E | null; findByLabelText(t: Texto): Promise<E>;
    getByText(t: Texto): E; getAllByText(t: Texto): E[]; queryByText(t: Texto): E | null; findByText(t: Texto): Promise<E>;
    getByAltText(t: Texto): E; getByDisplayValue(t: Texto): E; getByTestId(t: Texto): E;
  }
  export const screen: Consultas;
  export function within(el: HTMLElement): Consultas;
  export function render(ui: ReactElement, options?: { wrapper?: (p: { children: ReactNode }) => ReactNode }): Consultas & { container: HTMLElement; rerender(ui: ReactElement): void; unmount(): void };
  export function renderHook<R, P>(cb: (props: P) => R, options?: { initialProps?: P }): { result: { current: R }; rerender(props?: P): void; unmount(): void };
  export function waitFor<T>(cb: () => T | Promise<T>, options?: { timeout?: number }): Promise<T>;
  export function act(cb: () => void | Promise<void>): Promise<void>;
}
declare module '@testing-library/user-event' {
  export interface UserEvent {
    click(el: Element): Promise<void>; dblClick(el: Element): Promise<void>; type(el: Element, text: string): Promise<void>; clear(el: Element): Promise<void>; tab(o?: { shift?: boolean }): Promise<void>; keyboard(text: string): Promise<void>; hover(el: Element): Promise<void>;
    selectOptions(el: Element, values: string | string[]): Promise<void>;
  }
  const userEvent: UserEvent & { setup(): UserEvent };
  export default userEvent;
}

# 03. Modern Angular (v16–v18+), Signals & RxJS: Basic & Screening Interview Guide

> **Target Audience:** Frontend Developers and Full-Stack Engineers preparing for Technical Screening Rounds, Standard Frontend Interviews, and Fast Topic Revision.  
> **Philosophy:** Direct answers, intuitive real-life mental models, clear plain English explanations, zero cognitive overload, and practical production tips.

---

## Table of Contents
- [Part 1: Core Modern Angular & Signals Rapid Revision](#part-1-core-modern-angular--signals-rapid-revision)
  - [1.1 Standalone Components & Directives](#11-standalone-components--directives)
  - [1.2 Built-in Control Flow (@if, @for, @switch)](#12-built-in-control-flow-if-for-switch)
  - [1.3 Deferrable Views (@defer)](#13-deferrable-views-defer)
  - [1.4 Functional Dependency Injection via inject()](#14-functional-dependency-injection-via-inject)
  - [1.5 Angular Signals & The Reactive Trio](#15-angular-signals--the-reactive-trio)
  - [1.6 RxJS Flattening Operators](#16-rxjs-flattening-operators)
  - [1.7 Memory Leak Prevention & Teardown Mechanics](#17-memory-leak-prevention--teardown-mechanics)
  - [1.8 Change Detection Optimization (OnPush)](#18-change-detection-optimization-onpush)
  - [1.9 Functional Interceptors & Route Guards](#19-functional-interceptors--route-guards)
  - [1.10 Modern State Management with SignalStore](#110-modern-state-management-with-signalstore)
- [Part 2: Top 30 High-Frequency Angular Screening Questions & Answers](#part-2-top-30-high-frequency-angular-screening-questions--answers)

---

# Part 1: Core Modern Angular & Signals Rapid Revision

### 1.1 Standalone Components & Directives
Standalone components eliminate NgModule containers. Every component declares its own dependencies directly inside its `imports` array. This makes components self-contained, simpler to test, and enables dead-code elimination [tree-shaking] in modern bundlers.

### 1.2 Built-in Control Flow (@if, @for, @switch)
Modern Angular replaces structural directives (`*ngIf`, `*ngFor`) with compiler-level control blocks. The `@if` block handles branches natively, while `@for` mandates a tracking key [track] and offers an `@empty` block, eliminating wrapper allocations.

### 1.3 Deferrable Views (@defer)
Deferrable views split heavy component templates into separate JavaScript chunks. Angular loads these chunks lazily based on declarative browser triggers, including viewport visibility [viewport], user interaction [interaction], or browser idle time [idle].

### 1.4 Functional Dependency Injection via inject()
The `inject()` function resolves dependencies during class property initialization and functional route guards. It eliminates boilerplate constructors and resolves tokens within the active injection frame [injection context].

### 1.5 Angular Signals & The Reactive Trio
Signals provide fine-grained, synchronous reactivity. A `signal()` holds mutable state, `computed()` derives cached values lazily, and `effect()` schedules side effects via Angular's `EffectScheduler` during change detection when dependencies change.

### 1.6 RxJS Flattening Operators
Higher-order observables require flattening strategies:
- `switchMap`: cancels stale in-flight requests, ideal for typeahead search.
- `mergeMap`: runs child streams concurrently in parallel, ideal for independent reads.
- `concatMap`: queues child streams in strict order, ideal for sequential writes.
- `exhaustMap`: ignores new emissions while active, ideal for login and submit buttons.

### 1.7 Memory Leak Prevention & Teardown Mechanics
Unclosed asynchronous subscriptions retain component references in memory. Modern Angular cleans them up automatically using `takeUntilDestroyed()`, `DestroyRef`, or declarative `toSignal()` bridges.

### 1.8 Change Detection Optimization (OnPush)
Default change detection checks the entire component tree on any asynchronous event. `ChangeDetectionStrategy.OnPush` prunes subtrees, re-checking only when input references change, signals update, or events fire inside the component.

### 1.9 Functional Interceptors & Route Guards
Angular replaces class-based middleware with lightweight functions (`HttpInterceptorFn`, `CanActivateFn`). They compose cleanly with `provideHttpClient(withInterceptors([...]))` and `provideRouter()`.

### 1.10 Modern State Management with SignalStore
NgRx SignalStore provides lightweight, modular state management. Each state slice is a signal; `computed` caches its result until an input changes. It eliminates actions and reducers while remaining fully tree-shakeable.

---

# Part 2: Top 30 High-Frequency Angular Screening Questions & Answers

## Q1: What are Angular component lifecycle hooks and what is their execution order?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Lifecycle hooks** are the deterministic sequence of methods Angular executes from component creation to DOM teardown.

**🗣️ Spoken answer (30–45 seconds)**
Angular manages components through a strict lifecycle sequence: **ngOnChanges** runs when parent input bindings are reassigned by reference, followed by **ngOnInit** which runs once to dispatch initial data loading. Content projection hooks resolve before view rendering hooks verify the DOM tree. Finally, **ngOnDestroy** cleans active resources before DOM teardown. The framework enforces **unidirectional data flow**, preventing property changes during render passes. In an admin dashboard we maintained, moving initial API fetches from the constructor to **ngOnInit** prevented undefined-input initialization bugs.

**🎯 Terms the interviewer listens for**
- ⭐ **ngOnInit** — runs once after initial input bindings are set
- ⭐ **ngOnChanges** — fires when bound input references change (not in-place mutations)
- ⭐ **ngOnDestroy** — cleans resources before DOM teardown
- **ngAfterViewInit** — fires when template views render
- **Unidirectional data flow** — prevents updates during render cycles

**🧠 Memory hook**
Think of hotel guest check-in: register at desk, enter room, unpack luggage, inspect view, check out.

**💻 Code**
```typescript
// ❌ Bad: heavy call inside constructor
constructor(private http: HttpClient) {
  this.http.get('/users').subscribe();
}

// ✅ Good: dispatch initial calls in ngOnInit
ngOnInit(): void {
  this.userService.loadUsers();
}
```

**⚠️ Likely follow-up**
*Question:* Why avoid HTTP requests in the constructor?
*Answer:* Inputs are undefined in the constructor, and it tightly couples class creation with networking, breaking isolated unit tests.

**📊 Quick comparison**
| Hook | Timing | Purpose |
| :--- | :--- | :--- |
| `ngOnChanges` | Input reference reassignment | Reacts to new input references |
| `ngOnInit` | After first changes | Dispatches HTTP requests |
| `ngAfterViewInit` | Template view rendered | Initializes DOM widgets |
| `ngOnDestroy` | Before DOM removal | Cleans active subscriptions |

**🔬 Under the hood (optional)**
Angular compiles component templates into view definition nodes. The runtime traverses this tree top-down, invoking hooks at defined instruction boundaries.

---

## Q2: What is the difference between Angular Signals and RxJS Observables?
*Commonly asked at: Accenture, Capgemini, Infosys, Deloitte*

**⚡ One-line answer**
**Signal** is a synchronous reactive value holding state, while an Observable streams asynchronous events over time.

**🗣️ Spoken answer (30–45 seconds)**
A **Signal** holds a synchronous value that always represents current state and notifies readers through a dependency graph. An **Observable** streams asynchronous events over time, excelling at cancellation, debounce timing, and WebSocket feeds. The bridge function **toSignal()** converts observable streams into reactive signals with automatic teardown tied to the host lifecycle. Signals provide **fine-grained reactivity**, updating only affected DOM nodes without zone checking. In a telemetry dashboard we refactored, migrating high-frequency view models to signals eliminated redundant zone checks across complex widget grids.

**🎯 Terms the interviewer listens for**
- ⭐ **Signal** — synchronous reactive value notifying dependent readers
- ⭐ **Observable** — stream emitting asynchronous events over time
- ⭐ **toSignal()** — bridges observable streams into reactive signals
- **Push-pull graph** — efficient dependency notification and calculation
- **Fine-grained reactivity** — updates only affected DOM nodes

**🧠 Memory hook**
A signal is a whiteboard showing today's temperature; an observable is a live radio broadcast of weather updates.

**💻 Code**
```typescript
// ❌ Bad: manual subscription to manage value
user$.subscribe(u => {
  this.user = u;
});

// ✅ Good: declarative signal conversion without boilerplate
readonly user = toSignal(this.userService.user$);
```

**⚠️ Likely follow-up**
*Question:* When should you still use RxJS instead of Signals?
*Answer:* Use RxJS for event orchestration requiring time operators like debounce, switchMap cancellation, or multi-cast WebSocket streams.

**📊 Quick comparison**
| Feature | Signals | RxJS Observables |
| :--- | :--- | :--- |
| **Data model** | Current synchronous value | Asynchronous stream over time |
| **Initial value** | Always present synchronously | May emit lazily later |
| **Operators** | computed, effect | debounce, switchMap, retry |
| **Teardown** | Automatic graph cleanup | Unsubscribe or takeUntilDestroyed |

**🔬 Under the hood (optional)**
Signals use a push-pull reactive graph. When a signal updates, dirty flags push forward, and consumers pull fresh values only on read.

---

## Q3: How do you pass data between parent and child components using modern primitives?
*Commonly asked at: TCS, Cognizant, HCL, Accenture*

**⚡ One-line answer**
**Signal inputs** and functional component APIs are reactive primitives like input(), output(), and model() that synchronize parent-child data and events.

**🗣️ Spoken answer (30–45 seconds)**
Replacing legacy `@Input()` and `@Output()` decorators used in Angular 14–16 codebases, modern Angular provides functional primitives. The **input()** function creates a read-only signal property holding parent data, and **input.required()** enforces mandatory inputs at compile time. Component events dispatch through **output()**, a lightweight emitter with zero EventEmitter overhead. For bidirectional sync, **model()** creates a two-way writable signal that emits change events back to parents automatically. Migrating our shared form controls from decorator inputs to **input()** and **model()** eliminated bulky ngOnChanges checks.

**🎯 Terms the interviewer listens for**
- ⭐ **input()** — read-only signal input property from parent
- ⭐ **output()** — lightweight native event emitter to parent
- ⭐ **model()** — two-way synchronized writable signal between components
- **input.required()** — mandates property passing at compile time
- **Two-way binding** — synchronizes state across component boundaries

**🧠 Memory hook**
input() is a read-only glass display; output() is a service bell; model() is a walkie-talkie between parent and child.

**💻 Code**
```typescript
// ❌ Bad: legacy decorator with ngOnChanges
@Input() count = 0;
@Output() countChange = new EventEmitter<number>();

// ✅ Good: modern two-way model signal
readonly count = model(0);
```

**⚠️ Likely follow-up**
*Question:* Can a child component write directly to an input() signal?
*Answer:* No. An InputSignal is strictly read-only; attempting to set it triggers a compile error. Use model() for writable bindings.

**📊 Quick comparison**
| Primitive | Direction | Mutability |
| :--- | :--- | :--- |
| `input()` | Parent to child | Read-only signal |
| `output()` | Child to parent | Event dispatcher |
| `model()` | Two-way sync | Writable signal |

**🔬 Under the hood (optional)**
The compiler transforms input() calls into InputSignal nodes, wiring parent bindings directly into the child component's reactive graph.

---

## Q4: What is the difference between ViewChild and ContentChild?
*Commonly asked at: Wipro, Infosys, Tech Mahindra, Capgemini*

**⚡ One-line answer**
**ViewChild** means querying internal template elements, while ContentChild queries external projected markup from ng-content.

**🗣️ Spoken answer (30–45 seconds)**
The **ViewChild** query accesses internal DOM elements located in a component's own template once views render. Conversely, **ContentChild** queries external elements provided through **content projection**, which inserts parent markup into ng-content slots. Because projected markup instantiates first, ContentChild resolves in ngAfterContentInit before ViewChild resolves in ngAfterViewInit. Modern Angular provides the **viewChild()** signal primitive to eliminate static resolution flags. In a shared dialog wrapper we built, querying footer actions via ContentChild allowed callers to plug in custom buttons cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **ViewChild** — queries elements inside a component's own template
- ⭐ **ContentChild** — queries external elements projected via ng-content slots
- ⭐ **Content projection** — inserting external parent markup into component templates
- **viewChild()** — modern signal-based template DOM query primitive
- **ngAfterViewInit** — hook executing after template views render

**🧠 Memory hook**
ViewChild is inspecting the TV you bought inside your apartment; ContentChild is inspecting luggage brought by your guest.

**💻 Code**
```typescript
// ❌ Bad: accessing view elements before initialization
ngOnInit(): void {
  this.chart?.draw(); // undefined!
}

// ✅ Good: access after view materializes
ngAfterViewInit(): void {
  this.chart?.draw();
}
```

**⚠️ Likely follow-up**
*Question:* What happens if an element queried by ViewChild is hidden inside an @if block?
*Answer:* If the condition is false, ViewChild returns undefined. Signal-based viewChild() automatically emits the element whenever it renders.

**📊 Quick comparison**
| Query | Target | Hook Resolution |
| :--- | :--- | :--- |
| `ViewChild` | Internal template element | `ngAfterViewInit` |
| `ContentChild` | Projected `<ng-content>` element | `ngAfterContentInit` |
| `viewChild()` | Signal reactive element | Reactive signal value |

**🔬 Under the hood (optional)**
View queries traverse the component view hierarchy, while content queries traverse Angular's TView and LView content nodes before slot projection (not Shadow DOM light DOM unless ViewEncapsulation.ShadowDom is enabled).

---

## Q5: What is the difference between structural directives and attribute directives?
*Commonly asked at: Cognizant, Accenture, TCS, Persistent*

**⚡ One-line answer**
**Structural directives** are directives that modify DOM layout by adding or removing elements, unlike attribute directives that alter appearance.

**🗣️ Spoken answer (30–45 seconds)**
Traditional **structural directives** like `*ngIf` and `*ngFor` desugar into hidden `<ng-template>` blocks to add, remove, or replace DOM elements, whereas **attribute directives** change an existing element's style or behavior. Modern Angular replaces structural directives with built-in **control flow** blocks like `@if` and `@for`. When rendering lists, `@for` mandates a **track expression**, a unique key preserving DOM element identity during array updates. This lowers directly into optimized **compiler template instructions**, avoiding directive class allocations. Switching a dense order table from `*ngFor` to `@for` with ID tracking stopped full-row DOM recreation on filter updates.

**🎯 Terms the interviewer listens for**
- ⭐ **Structural directives** — modify DOM layout by adding or removing elements
- ⭐ **Attribute directives** — alter appearance or behavior of existing elements
- ⭐ **track expression** — preserves DOM identity during list reconciliation loops
- **Compiler template instructions** — optimized Ivy instructions generated for `@if` and `@for`
- **Control flow** — compiler-native blocks replacing structural directive overhead

**🧠 Memory hook**
A structural directive adds or knocks down a wall; an attribute directive paints that wall blue.

**💻 Code**
```typescript
// ❌ Bad: unkeyed loop recreates entire DOM on changes
<div *ngFor="let item of items">
  {{ item.name }}
</div>

// ✅ Good: mandatory track expression preserves DOM nodes
@for (item of items(); track item.id) {
  <div>{{ item.name }}</div>
}
```

**⚠️ Likely follow-up**
*Question:* Why does modern @for mandate a track expression?
*Answer:* Tracking keys allow Angular's list diffing algorithm to match array items with DOM nodes, preventing expensive element destructions on reorders.

**📊 Quick comparison**
| Type | DOM Impact | Modern Syntax |
| :--- | :--- | :--- |
| **Structural** | Adds/removes elements | `@if`, `@for`, `@switch` |
| **Attribute** | Alters styling/behavior | `[class]`, custom directives |

**🔬 Under the hood (optional)**
Modern control flow lowers into native Ivy conditional and repeater instructions, bypassing directive class allocations completely.

---

## Q6: What is the difference between pure and impure pipes?
*Commonly asked at: Infosys, Deloitte, LTIMindtree, Wipro*

**⚡ One-line answer**
**Pure pipe** means a pipe executing only when input references change, caching results for identical values.

**🗣️ Spoken answer (30–45 seconds)**
Angular pipes transform values inside template expressions. A **pure pipe** executes only when its input arguments change by reference, using **memoization** to cache results for identical inputs. Conversely, an **impure pipe** executes during every change detection cycle regardless of whether inputs changed. Running expensive calculations inside an impure pipe causes typing lag and sluggish scrolling. When we replaced an impure search filter pipe with a computed signal on an admin inventory grid, typing became instant and scrolling stayed smooth.

**🎯 Terms the interviewer listens for**
- ⭐ **Pure pipe** — executes only on input primitive or reference changes
- ⭐ **Impure pipe** — executes during every change detection cycle indiscriminately
- ⭐ **Memoization** — caches computation outputs for identical input parameters
- **Change detection cycle** — dirty-checking pass traversing the component tree
- **Reference equality** — evaluating object identity using Object.is comparison

**🧠 Memory hook**
A pure pipe is an exam results board updated only on new scores; an impure pipe is a clock ticking continuously.

**💻 Code**
```typescript
// ❌ Bad: impure pipe runs on every change cycle
@Pipe({ name: 'filter', pure: false })
export class BadFilterPipe implements PipeTransform {
  transform(items: Item[]): Item[] { return items; }
}

// ✅ Good: pure pipe evaluates only on reference change
@Pipe({ name: 'format', pure: true })
export class GoodFormatPipe implements PipeTransform {
  transform(val: string): string { return val.trim(); }
}
```

**⚠️ Likely follow-up**
*Question:* Why is an array filter pipe considered an anti-pattern?
*Answer:* Pushing items to arrays does not change reference identity so pure pipes miss it, while impure pipes run on every keystroke, degrading performance.

**📊 Quick comparison**
| Pipe Type | Execution Frequency | Default Setting |
| :--- | :--- | :--- |
| **Pure** | Only on input reference changes | `pure: true` (default) |
| **Impure** | Every change detection cycle | `pure: false` |

**🔬 Under the hood (optional)**
The compiler assigns a transform cache slot to pure pipes, evaluating them only when the input argument pointer diverges from the cached pointer.

---

## Q7: Explain Dependency Injection in Angular: providedIn root vs component-level providers.
*Commonly asked at: TCS, Accenture, Capgemini, Infosys*

**⚡ One-line answer**
**Root provider** means an application-wide tree-shakeable singleton, whereas a component provider scopes instances to component lifecycles.

**🗣️ Spoken answer (30–45 seconds)**
Angular utilizes **hierarchical DI**, resolving dependencies by traversing injector trees upward from elements to the root. Registering services with **providedIn: 'root'** creates an application-wide singleton that enables **tree-shaking** so bundlers strip unused services from production builds. Conversely, declaring **component providers** creates an isolated service instance scoped strictly to that component's lifecycle and its children. When the component unmounts, its scoped instance is destroyed. When building multi-step wizard dialogs, scoping form state to component-level providers guaranteed automatic cleanup on close.

**🎯 Terms the interviewer listens for**
- ⭐ **providedIn: 'root'** — registers an application-wide tree-shakeable singleton service
- ⭐ **Component providers** — scope service instances to a component lifecycle
- ⭐ **Hierarchical DI** — resolves tokens by traversing injector trees upward
- **ElementInjector** — injector associated with a specific DOM element
- **Tree-shaking** — bundler optimization stripping unreferenced registered services

**🧠 Memory hook**
Root provider is the building water tank shared by all; component provider is a personal water bottle in your desk drawer.

**💻 Code**
```typescript
// ❌ Bad: non-tree-shakeable module provider list
@NgModule({
  providers: [UserService]
})
export class AppModule {}

// ✅ Good: tree-shakeable root singleton declaration
@Injectable({ providedIn: 'root' })
export class UserService {}
```

**⚠️ Likely follow-up**
*Question:* What happens if both root and component declare the same service provider?
*Answer:* The component and its children resolve the component-level instance, shadowing the root singleton for that template branch.

**📊 Quick comparison**
| Provider Scope | Lifetime | Tree-Shakeable |
| :--- | :--- | :--- |
| `providedIn: 'root'` | Application lifecycle | Yes |
| `Component providers` | Component DOM lifetime | No |

**🔬 Under the hood (optional)**
Angular resolves dependencies by traversing the ElementInjector tree upward. If not found, it traverses the EnvironmentInjector hierarchy.

---

## Q8: What is Change Detection in Angular? Explain Default vs OnPush.
*Commonly asked at: Cognizant, Deloitte, Persistent, Capgemini*

**⚡ One-line answer**
**Change detection** means the process synchronizing component state with DOM views during asynchronous runtime events.

**🗣️ Spoken answer (30–45 seconds)**
The **change detection** mechanism synchronizes component state with the browser DOM whenever asynchronous tasks finish. The default strategy checks every component in the tree, whereas the **OnPush strategy** skips clean subtrees and re-checks a view only when an input reference changes, a read signal updates, an `async` pipe emits, or a local DOM event fires. If state changes outside those triggers, calling **markForCheck()** flags the component and its ancestors dirty for the upcoming pass. Switching an analytics widget grid to OnPush cut redundant change detection passes significantly.

**🎯 Terms the interviewer listens for**
- ⭐ **Change detection** — engine process synchronizing component state with DOM
- ⭐ **OnPush strategy** — skips clean component subtrees during change passes
- ⭐ **markForCheck()** — flags an OnPush component dirty for inspection
- **Zone.js** — monkey-patches browser APIs to notify Angular
- **Immutability** — creating new object references to trigger checks

**🧠 Memory hook**
Default is the colony watchman knocking on every single door; OnPush is the watchman checking only houses with delivery flags up.

**💻 Code**
```typescript
// ❌ Bad: default strategy runs on every unrelated event
@Component({
  template: `{{ calculateTotal() }}`
})
export class BadOrderComp {}

// ✅ Good: OnPush prunes checking unless input references change
@Component({
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class GoodOrderComp {}
```

**⚠️ Likely follow-up**
*Question:* How do you manually notify Angular to check an OnPush component?
*Answer:* Call `ChangeDetectorRef.markForCheck()` to mark the component and its ancestors dirty for the upcoming change detection pass.

**📊 Quick comparison**
| Strategy | Trigger Conditions | Performance |
| :--- | :--- | :--- |
| **Default** | Any asynchronous macro/microtask | High overhead |
| **OnPush** | New input ref, signal, async pipe, or event | Optimized |

**🔬 Under the hood (optional)**
OnPush components check ViewFlags to skip evaluating their own template when clean. In Angular v17+ with Signals local change detection, a non-dirty OnPush parent still traverses into child views marked with `HasChildViewsToRefresh`.

---

## Q9: Explain RxJS flattening operators: switchMap, mergeMap, concatMap, and exhaustMap.
*Commonly asked at: TCS, Infosys, Accenture, Wipro*

**⚡ One-line answer**
**Flattening operators** are RxJS operators that transform higher-order observables into single streams using distinct concurrency rules.

**🗣️ Spoken answer (30–45 seconds)**
Handling a **higher-order observable**, which is a stream that emits other observables, requires explicit flattening strategies. The **switchMap** operator cancels pending in-flight requests when a new value arrives, making it ideal for search typeahead. The **mergeMap** operator runs child streams concurrently in parallel, suitable for independent bulk reads. The **concatMap** operator queues inner streams in strict sequential order, preserving write order for financial transactions. Finally, **exhaustMap** ignores incoming triggers while an inner stream runs. Using switchMap on a product search bar eliminated out-of-order response bugs.

**🎯 Terms the interviewer listens for**
- ⭐ **switchMap** — cancels pending inner streams on new emissions
- ⭐ **mergeMap** — runs multiple inner streams concurrently in parallel
- ⭐ **concatMap** — queues inner streams in strict sequential order
- **exhaustMap** — ignores incoming emissions while inner stream runs
- **Higher-order observable** — an observable emitting inner observable streams

**🧠 Memory hook**
switchMap is changing TV channels; mergeMap is cooking multi-burner dishes; concatMap is supermarket billing; exhaustMap is an occupied restroom.

**💻 Code**
```typescript
// ❌ Bad: mergeMap causes out-of-order search responses
query$.pipe(
  mergeMap(q => this.http.get(`/search?q=${q}`))
);

// ✅ Good: switchMap cancels stale pending search requests
query$.pipe(
  switchMap(q => this.http.get(`/search?q=${q}`))
);
```

**⚠️ Likely follow-up**
*Question:* Which operator would you choose for file uploads and why?
*Answer:* Use concatMap if uploads must finish in strict sequence, or mergeMap with a concurrency limit for parallel throughput.

**📊 Quick comparison**
| Operator | Concurrency Rule | Primary Use Case |
| :--- | :--- | :--- |
| `switchMap` | Cancels active inner stream | Typeahead search |
| `mergeMap` | Runs parallel concurrently | Independent reads |
| `concatMap` | Queues in sequential order | Financial transactions |
| `exhaustMap` | Ignores incoming while busy | Submit & login buttons |

**🔬 Under the hood (optional)**
Higher-order operators manage inner subscription references, handling inner completion signals and outer unsubscriptions according to operator policy.

---

## Q10: How do you implement lazy loading and functional route guards in modern Angular?
*Commonly asked at: Capgemini, Cognizant, Deloitte, TCS*

**⚡ One-line answer**
**Lazy loading** means downloading component code on demand, while functional guards protect routes using lightweight functions.

**🗣️ Spoken answer (30–45 seconds)**
Modern routing achieves code splitting through **loadComponent**, a router instruction that lazily imports standalone component chunks via dynamic import expressions. To secure navigation, modern apps use **CanActivateFn**, a functional guard that resolves services with `inject()` without class boilerplate. Instead of calling imperative router navigations, guards return an atomic **UrlTree** redirect object to avoid competing navigation race conditions. Converting an enterprise portal from NgModule routing to lazy standalone components reduced the initial bundle download by forty percent.

**🎯 Terms the interviewer listens for**
- ⭐ **loadComponent** — lazily imports standalone component JavaScript chunks dynamically
- ⭐ **CanActivateFn** — functional route guard evaluating navigation access rules
- ⭐ **UrlTree** — router representation enabling atomic and safe redirects
- **Code splitting** — bundler optimization dividing bundles into route chunks
- **inject()** — resolves dependencies within functional guard execution frames

**🧠 Memory hook**
Lazy loading is ordering food courses sequentially; a functional guard is a restaurant host checking reservations before seating.

**💻 Code**
```typescript
// ❌ Bad: legacy class-based guard with CanActivate
@Injectable()
export class AuthGuard implements CanActivate {}

// ✅ Good: functional guard returning an atomic UrlTree
export const authGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  return auth.isLoggedIn() ? true : inject(Router).createUrlTree(['/login']);
};
```

**⚠️ Likely follow-up**
*Question:* Why is returning a UrlTree preferred over calling router.navigate() inside a guard?
*Answer:* Returning a UrlTree executes an atomic redirect that avoids competing navigation lifecycles, preserving clean browser navigation history.

**📊 Quick comparison**
| Modern Routing Feature | Replaced Legacy Feature | Advantage |
| :--- | :--- | :--- |
| `loadComponent` | `loadChildren` with NgModule | Granular chunking |
| `CanActivateFn` | `CanActivate` class interface | Zero class boilerplate |
| `UrlTree` return | `router.navigate()` in guard | Atomic redirect |

**🔬 Under the hood (optional)**
When the router navigates, it executes guards inside the route EnvironmentInjector before resolving the lazy-loaded chunk promise.

---

## Q11: Explain Reactive Forms vs Template-Driven Forms and custom validation.
*Commonly asked at: Infosys, Wipro, TCS, Accenture*

**⚡ One-line answer**
**Reactive Forms** means programmatic form models defined in TypeScript, whereas Template-Driven Forms rely on template directives.

**🗣️ Spoken answer (30–45 seconds)**
Angular provides two form architectures. Reactive forms build an explicit tree in TypeScript where **FormControl** tracks individual input values and status, while **FormGroup** aggregates child controls into structured models. This programmatic approach ensures synchronous access, compile-time type safety, and direct unit testability. Custom synchronous validation uses a **ValidatorFn**, a pure function returning error maps or null when valid. Conversely, template-driven forms rely on ngModel directives and asynchronous binding. Adopting typed reactive forms on a checkout flow caught invalid payload fields at compile time.

**🎯 Terms the interviewer listens for**
- ⭐ **FormControl** — tracks individual input field value and validation
- ⭐ **FormGroup** — aggregates collections of form controls into objects
- ⭐ **ValidatorFn** — pure function returning validation error maps or null
- **AsyncValidatorFn** — asynchronous validator returning observable validation status
- **Typed forms** — provides compile-time type safety across form trees

**🧠 Memory hook**
Reactive forms are an architect's blueprint drawn on paper; template forms are assembling a tent directly on site.

**💻 Code**
```typescript
// ❌ Bad: untyped loose form control declaration
const name = new FormControl('');

// ✅ Good: typed non-nullable form control with validator
const name = new FormControl('', {
  nonNullable: true,
  validators: [Validators.required]
});
```

**⚠️ Likely follow-up**
*Question:* What is the difference between setValue() and patchValue()?
*Answer:* setValue() enforces strict object structure and throws an error if any field is missing; patchValue() updates partial properties safely.

**📊 Quick comparison**
| Feature | Reactive Forms | Template-Driven Forms |
| :--- | :--- | :--- |
| **Model setup** | Programmatic in TypeScript | Declarative in template |
| **Data flow** | Synchronous | Asynchronous |
| **Type safety** | Strict compile-time typing | Loose template typing |
| **Testability** | Unit testable without DOM | Requires DOM rendering |

**🔬 Under the hood (optional)**
Form controls extend AbstractControl, maintaining status flags like VALID, INVALID, DIRTY, and TOUCHED, emitting changes on valueChanges observables.

---

## Q12: How do HTTP Interceptors work in modern Angular and how do you inject JWT tokens?
*Commonly asked at: Cognizant, Capgemini, Accenture, Persistent*

**⚡ One-line answer**
**HttpInterceptorFn** means a functional middleware that intercepts, clones, and attaches headers to outgoing HTTP requests.

**🗣️ Spoken answer (30–45 seconds)**
Modern Angular configures network middleware using **HttpInterceptorFn**, a functional interceptor registered via provideHttpClient. Because HTTP requests are immutable objects, the interceptor performs **request cloning** with `req.clone()` to attach a **JWT bearer token** in the Authorization header. It forwards the request by calling `next(clonedReq)` and intercepts errors using `catchError` for token refresh or redirects. In an internal reporting portal, a functional auth interceptor attached bearer tokens to protected calls and handled session timeouts centrally.

**🎯 Terms the interviewer listens for**
- ⭐ **HttpInterceptorFn** — functional middleware intercepting and transforming HTTP traffic
- ⭐ **Request cloning** — creating immutable request copies with modified headers
- ⭐ **JWT bearer token** — authorization credential attached to secure API calls
- **withInterceptors** — registers functional interceptors within HTTP client configuration
- **HttpHandlerFn** — forwards modified requests down the interceptor chain

**🧠 Memory hook**
An HTTP interceptor is a postal clerk stamping a security seal onto every outgoing envelope before shipping.

**💻 Code**
```typescript
// ❌ Bad: legacy class-based HttpInterceptor with NgModule
@Injectable()
export class AuthInterceptor implements HttpInterceptor {}

// ✅ Good: modern functional interceptor cloning bearer token
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const token = inject(AuthService).getToken();
  return next(token ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }) : req);
};
```

**⚠️ Likely follow-up**
*Question:* Why must you clone an HttpRequest instead of modifying headers directly?
*Answer:* HttpRequest objects are immutable to allow safe retries and avoid race conditions when multiple interceptors inspect the same request.

**📊 Quick comparison**
| Interceptor Style | Registration | Boilerplate |
| :--- | :--- | :--- |
| **Class-based** | `HTTP_INTERCEPTORS` multi-token | High class ceremony |
| **Functional** | `withInterceptors([fn])` | Minimal composable function |

**🔬 Under the hood (optional)**
Functional interceptors chain as an onion-style pipeline. The final handler invokes the platform XMLHttpRequest or Fetch backend.

---

## Q13: What causes memory leaks in Angular applications and how do you prevent them?
*Commonly asked at: TCS, Infosys, Deloitte, Wipro*

**⚡ One-line answer**
**Memory leak** means retaining unreleased object references in memory, preventing garbage collection of destroyed component trees.

**🗣️ Spoken answer (30–45 seconds)**
Memory leaks occur when long-lived services, uncancelled timers, or active subscriptions hold closures referencing destroyed components, resulting in a **detached DOM tree** retained in memory. Modern Angular prevents leaks using **takeUntilDestroyed()**, an operator tying observable lifetimes directly to the active injection context. Developers can also inject **DestroyRef** to run cleanup callbacks on teardown. Adopting `takeUntilDestroyed` across long-lived modal and live-feed streams eliminated gradual memory creep during extended user sessions.

**🎯 Terms the interviewer listens for**
- ⭐ **takeUntilDestroyed()** — operator unsubscribing streams automatically on component destruction
- ⭐ **DestroyRef** — injectable coordinator registering cleanup callbacks on teardown
- ⭐ **Detached DOM tree** — uncollected DOM nodes retained by active closures
- **toSignal()** — bridges observables to signals with automatic teardown
- **Garbage collection** — runtime process reclaiming memory of unreachable objects

**🧠 Memory hook**
An unclosed subscription is an ongoing magazine subscription delivering to an empty house after you move away.

**💻 Code**
```typescript
// ❌ Bad: unmanaged subscription leaks component reference
ngOnInit(): void {
  this.userService.data$.subscribe();
}

// ✅ Good: automatic teardown tied to injection context
private readonly data = toSignal(this.userService.data$);
```

**⚠️ Likely follow-up**
*Question:* Do HTTP requests from HttpClient cause memory leaks if left unsubscribed?
*Answer:* HttpClient observables emit once and complete automatically, releasing references; however, uncompleted responses can still execute on unmounted components.

**📊 Quick comparison**
| Teardown Approach | Lifecycle Anchor | Boilerplate |
| :--- | :--- | :--- |
| `takeUntilDestroyed()` | Current `DestroyRef` | Zero manual hooks |
| `toSignal()` | Injection context | Built-in teardown |
| `AsyncPipe` | Template DOM lifetime | Automatic |
| `ngOnDestroy` manual | Component teardown | High manual risk |

**🔬 Under the hood (optional)**
When an outer observable retains an inner subscriber callback referencing `this`, the V8 engine marks the entire component closure reachable.

---

## Q14: What is the exact difference between signal, computed, and effect?
*Commonly asked at: Accenture, Cognizant, Capgemini, Infosys*

**⚡ One-line answer**
**Signal** means a writable reactive value, computed derives memoized values, and effect runs reactive side effects.

**🗣️ Spoken answer (30–45 seconds)**
The signals trio powers fine-grained reactivity. The **signal()** primitive holds writable state updated via `set()` or `update()`. The **computed()** primitive defines a lazily evaluated, memoized derivation that recalculates only when read and its dependencies have changed. The **effect()** primitive runs side effects like logging or DOM sync, scheduled through Angular's **EffectScheduler** during change detection (`ApplicationRef.tick()`) rather than directly on browser `queueMicrotask()`. Avoid writing to signals inside effects to prevent update loops. Replacing manual RxJS subscription chains with computed signals simplified our pricing summary calculations.

**🎯 Terms the interviewer listens for**
- ⭐ **signal()** — writable reactive state container primitive holding values
- ⭐ **computed()** — lazily evaluated memoized derived signal calculation
- ⭐ **effect()** — EffectScheduler-driven consumer running side effects during change detection
- **Push-pull graph** — reactive DAG propagating dirty flags and pulling
- **Reactive context** — execution scope tracking accessed signal producers dynamically

**🧠 Memory hook**
signal is an Excel number cell; computed is an Excel formula cell; effect is an email alert sent when totals change.

**💻 Code**
```typescript
// ❌ Bad: using effect to calculate derived state
effect(() => {
  this.total.set(this.qty() * this.price());
}, { allowSignalWrites: true });

// ✅ Good: pure declarative derived state with computed
readonly total = computed(() => this.qty() * this.price());
```

**⚠️ Likely follow-up**
*Question:* Can a computed signal write to another signal?
*Answer:* No. Computed expressions must remain pure read-only derivations; writing to any signal inside `computed()` throws an `NG0600` runtime error (though mutating plain JS variables is not blocked by `NG0600`, it breaks purity).

**📊 Quick comparison**
| Primitive | Writable | Evaluation | Primary Purpose |
| :--- | :--- | :--- | :--- |
| `signal()` | Yes (`.set`, `.update`) | Immediate | State storage |
| `computed()` | No (Read-only) | Lazy on read | Derived state |
| `effect()` | No (Side effect) | Change detection (`EffectScheduler`) | DOM sync, logging |

**🔬 Under the hood (optional)**
Computed nodes track producer versions. On read, if all upstream producer versions match cached versions, the memoized value returns immediately.

---

## Q15: Why is mutating a Signal array directly with push an anti-pattern?
*Commonly asked at: TCS, Wipro, Tech Mahindra, Capgemini*

**⚡ One-line answer**
**Signal immutability** means signals require new object references to notify consumers, which direct array mutations fail to provide.

**🗣️ Spoken answer (30–45 seconds)**
Angular Signals determine state changes using **Object.is**, comparing previous and new values by reference. Calling `this.items().push(newItem)` mutates the array in place without calling `set()` or `update()`, so the signal never even runs an update check. Even if you pass that same mutated array back to `set()` or `update()`, `Object.is` sees the identical memory reference and skips consumer notifications. Instead, perform an **immutable update** by returning a fresh array reference via **update()** and spread syntax. Switching to immutable signal updates fixed missing line-item renders in an order cart we debugged.

**🎯 Terms the interviewer listens for**
- ⭐ **Object.is** — equality algorithm evaluating whether signal values changed
- ⭐ **update()** — method modifying signal values via pure transformations
- ⭐ **Immutable update** — producing fresh object references without in-place mutation
- **Reference equality** — comparing memory addresses to determine value changes
- **Dirty marking** — flagging downstream reactive consumers for view re-evaluation

**🧠 Memory hook**
Direct array push is writing a note inside an old book; immutable update is publishing a new edition with a fresh cover.

**💻 Code**
```typescript
// ❌ Bad: in-place mutation never triggers set(), and returning the same ref fails Object.is
this.items.update(list => {
  list.push(newItem);
  return list; // Same reference -> Object.is returns true -> UI misses update!
});

// ✅ Good: update returns a brand-new array reference
this.items.update(list => [...list, newItem]);
```

**⚠️ Likely follow-up**
*Question:* How can you supply a custom equality comparison function to a signal?
*Answer:* Pass an options object with an equal function: `signal(value, { equal: (a, b) => customComparison(a, b) })`.

**📊 Quick comparison**
| Mutation Style | Reference Identity | Signal Notification |
| :--- | :--- | :--- |
| `.push()` returning same ref | Unchanged (`prev === next`) | Dropped (No UI update) |
| `.update([...list])` | New reference (`prev !== next`) | Emitted (UI updates) |

**🔬 Under the hood (optional)**
Signal nodes execute `equal(prevValue, nextValue)`. If true, the node returns without bumping its version or dirtying downstream consumers.

---

## Q16: What causes ExpressionChangedAfterItHasBeenCheckedError and how do you fix it?
*Commonly asked at: Infosys, Deloitte, Cognizant, TCS*

**⚡ One-line answer**
**ExpressionChangedError** means a binding value changed during the development verification pass after change detection finished.

**🗣️ Spoken answer (30–45 seconds)**
This development-only error enforces **unidirectional data flow**, requiring parent data to flow downward without child mutations during rendering. After change detection runs, Angular executes a **verification pass** in dev mode to assert that template bindings have not altered since evaluation. Modifying parent properties inside **ngAfterViewInit** violates this rule and triggers the error. The fix involves moving updates to ngOnInit or deferring them with `queueMicrotask()`. Moving late form-status updates into signals resolved this timing error in a multi-step wizard we built.

**🎯 Terms the interviewer listens for**
- ⭐ **Unidirectional data flow** — rule stating data must flow strictly downward
- ⭐ **Verification pass** — development-only second check ensuring binding value stability
- ⭐ **ngAfterViewInit** — lifecycle hook frequently causing late binding mutations
- **queueMicrotask()** — schedules state updates into the next microtask
- **ChangeDetectorRef** — service controlling manual change detection execution cycles

**🧠 Memory hook**
It is like a bill inspector approving your grocery invoice, only for a cashier to add an item immediately after signing.

**💻 Code**
```typescript
// ❌ Bad: mutating parent property after view is checked
ngAfterViewInit(): void {
  this.parent.title = 'Updated';
}

// ✅ Good: update state via microtask or signal
ngAfterViewInit(): void {
  queueMicrotask(() => this.parent.title.set('Updated'));
}
```

**⚠️ Likely follow-up**
*Question:* Does ExpressionChangedAfterItHasBeenCheckedError ever throw in production builds?
*Answer:* No. The second verification pass runs only in development mode to catch unstable bindings and race conditions before deployment.

**📊 Quick comparison**
| Environment | Verification Pass | Error Thrown |
| :--- | :--- | :--- |
| **Development** | Runs second check pass | Yes (fails fast) |
| **Production** | Disabled for performance | No (silent inconsistency) |

**🔬 Under the hood (optional)**
In debug mode, `ApplicationRef.tick()` runs `checkAndUpdate()` followed by a second `checkNoChangesNode()` sweep to verify binding equality.

---

## Q17: What is the difference between ViewChild static true and static false?
*Commonly asked at: Wipro, TCS, Accenture, HCL*

**⚡ One-line answer**
**Static resolution** means resolving ViewChild queries before change detection in ngOnInit rather than after rendering in ngAfterViewInit.

**🗣️ Spoken answer (30–45 seconds)**
The static option determines query resolution timing. Setting **static: true** instructs Angular to resolve the query before change detection runs, making the element available in ngOnInit. However, this works only if the target is always present in the template. When elements sit inside conditional blocks, developers must use **static: false**, resolving the element after rendering in ngAfterViewInit. Modern Angular replaces both with **viewChild()**, a signal-based query that updates reactively whenever elements appear. Switching chart canvas refs to `viewChild()` signals cleaned up conditional `@if` initialization bugs.

**🎯 Terms the interviewer listens for**
- ⭐ **static: true** — resolves query before change detection in ngOnInit
- ⭐ **static: false** — resolves query after template rendering in ngAfterViewInit
- ⭐ **viewChild()** — modern signal-based query primitive handling dynamic rendering
- **Conditional DOM** — template elements wrapped inside @if structural blocks
- **ElementRef** — wrapper granting direct access to native DOM

**🧠 Memory hook**
static: true is checking your luggage before boarding; static: false is collecting luggage at the arrivals carousel after landing.

**💻 Code**
```typescript
// ❌ Bad: static true on conditional element returns undefined
@ViewChild('modal', { static: true })
modal!: ElementRef; // fails if inside @if!

// ✅ Good: modern viewChild signal updates dynamically
readonly modal = viewChild<ElementRef>('modal');
```

**⚠️ Likely follow-up**
*Question:* When should you still use static: true in legacy code?
*Answer:* Use it only when you need to configure form controls or third-party adapters in ngOnInit before view rendering.

**📊 Quick comparison**
| Configuration | Available In | Works Inside @if |
| :--- | :--- | :--- |
| `{ static: true }` | `ngOnInit` | No |
| `{ static: false }` | `ngAfterViewInit` | Yes |
| `viewChild()` signal | Reactively on render | Yes |

**🔬 Under the hood (optional)**
Static queries resolve during component view creation, whereas dynamic queries re-run during embedded view container updates.

---

## Q18: How do forkJoin, combineLatest, and withLatestFrom differ?
*Commonly asked at: Cognizant, Infosys, Deloitte, Capgemini*

**⚡ One-line answer**
**Combination operators** are RxJS operators that join multiple streams using distinct emission and completion rules.

**🗣️ Spoken answer (30–45 seconds)**
These RxJS operators combine multiple streams under different triggers. The **forkJoin** operator acts like Promise.all, waiting for all source observables to complete before emitting their final values as an array (for array inputs) or a dictionary object (for object inputs). The **combineLatest** operator emits an array of current values whenever any source emits, provided each has emitted at least once. The **withLatestFrom** operator samples secondary streams only when its primary stream emits. We used forkJoin on dashboard startup to load user permissions and workspace settings in parallel.

**🎯 Terms the interviewer listens for**
- ⭐ **forkJoin** — waits for all source streams to complete
- ⭐ **combineLatest** — emits latest values whenever any source stream updates
- ⭐ **withLatestFrom** — samples secondary streams only when master stream emits
- **Completion requirement** — condition where streams must close before emitting
- **Cold observable** — stream initiating execution upon receiving a subscription

**🧠 Memory hook**
forkJoin is waiting for all team members to arrive before leaving; combineLatest is updating a score display whenever anyone scores.

**💻 Code**
```typescript
// ❌ Bad: sequential subscriptions delay startup
this.getA().subscribe(() => {
  this.getB().subscribe();
});

// ✅ Good: parallel execution with forkJoin
forkJoin({ a: this.getA(), b: this.getB() }).subscribe();
```

**⚠️ Likely follow-up**
*Question:* What happens if one source stream inside forkJoin throws an error?
*Answer:* The entire forkJoin operation aborts immediately and errors out, dropping values from any other completed sibling streams.

**📊 Quick comparison**
| Operator | Trigger Condition | Requires Completion |
| :--- | :--- | :--- |
| `forkJoin` | All sources complete | Yes |
| `combineLatest` | Any source emits new value | No |
| `withLatestFrom` | Master stream emits | No |

**🔬 Under the hood (optional)**
forkJoin buffers the latest emission of each stream. When its completion countdown hits zero, it emits the aggregated array or dictionary object and completes.

---

## Q19: What is the difference between Subject, BehaviorSubject, and ReplaySubject?
*Commonly asked at: TCS, Accenture, LTIMindtree, Persistent*

**⚡ One-line answer**
**Subject** means a multicast observable, whereas BehaviorSubject requires seed values and ReplaySubject replays buffered histories.

**🗣️ Spoken answer (30–45 seconds)**
RxJS subjects serve as both observables and observers. A plain **Subject** emits only future values to subscribers, retaining no history. A **BehaviorSubject** requires an initial seed value, always holds its current state, and replays that value immediately to new subscribers while active (though not after completion). A **ReplaySubject** buffers a specified count of historical values without requiring an initial value, replaying them even after completion. In a legacy Angular app we migrated, BehaviorSubject held authenticated user profile state before we adopted Signals.

**🎯 Terms the interviewer listens for**
- ⭐ **Subject** — multicast observable emitting only future values to subscribers
- ⭐ **BehaviorSubject** — holds current value and replays seed value
- ⭐ **ReplaySubject** — replays specified buffer of historical values to late subscribers
- **Multicasting** — sharing a single execution among multiple downstream observers
- **getValue()** — synchronously reads the current value of BehaviorSubject

**🧠 Memory hook**
Subject is live radio; BehaviorSubject is a digital clock showing current time; ReplaySubject is DVR recording past shows.

**💻 Code**
```typescript
// ❌ Bad: late subscriber misses previous emission
const user$ = new Subject<User>();
user$.next({ name: 'Alex' });

// ✅ Good: BehaviorSubject replays current authenticated user
const user$ = new BehaviorSubject<User | null>(null);
user$.next({ name: 'Alex' });
```

**⚠️ Likely follow-up**
*Question:* Why prefer Signals over BehaviorSubject for component state in modern Angular?
*Answer:* Signals require no manual unsubscription, provide glitch-free computed derivations, and trigger fine-grained zoneless change detection natively.

**📊 Quick comparison**
| Subject Type | Requires Initial Value | Late Subscriber Receives |
| :--- | :--- | :--- |
| `Subject` | No | Future emissions only |
| `BehaviorSubject` | Yes | Most recent value |
| `ReplaySubject(n)` | No | Past `n` emitted values |

**🔬 Under the hood (optional)**
BehaviorSubject overrides `_subscribe` to call `next()` immediately with its internal `_value` buffer before registering the observer.

---

## Q20: How do you share state between unrelated components using modern Angular?
*Commonly asked at: Infosys, Cognizant, Capgemini, Deloitte*

**⚡ One-line answer**
**Signal state service** means an injectable singleton holding writable signals and exposing read-only signals to components.

**🗣️ Spoken answer (30–45 seconds)**
Sharing state across unrelated components in modern Angular relies on an **injectable service** registered with `providedIn: 'root'`. The service manages private writable signals and exposes them publicly using **asReadonly()**, preventing external consumers from mutating state directly. Consumers read state and derive values via **computed()** signals with zero subscription overhead. For complex global stores, teams adopt NgRx SignalStore. An e-commerce storefront we built used a signal state service to synchronize cart counts across the header, catalog, and checkout drawer.

**🎯 Terms the interviewer listens for**
- ⭐ **Injectable service** — singleton class distributing state across independent components
- ⭐ **asReadonly()** — restricts writable signals to read-only views for consumers
- ⭐ **computed()** — derives cached state automatically across the application
- **providedIn: 'root'** — declares application-wide tree-shakeable singleton services
- **SignalStore** — modern NgRx state management library built on signals

**🧠 Memory hook**
A shared state service is a central bank vault; components can check their balance anytime, but only teller methods can update funds.

**💻 Code**
```typescript
// ❌ Bad: exposing writable BehaviorSubject publicly
public count$ = new BehaviorSubject(0);

// ✅ Good: private writable signal with public read-only view
private readonly _cart = signal<CartItem[]>([]);
readonly cart = this._cart.asReadonly();
```

**⚠️ Likely follow-up**
*Question:* What is the risk of exposing a writable signal directly from a shared service?
*Answer:* Any consuming component could mutate state arbitrarily using `.set()`, bypassing business validation and breaking predictable state management.

**📊 Quick comparison**
| Pattern | Boilerplate | Auto-Teardown |
| :--- | :--- | :--- |
| **Signal Service** | Minimal | Automatic |
| **BehaviorSubject Service** | Moderate | Requires unsubscribe |
| **Classic NgRx Store** | High | Automatic via selectors |

**🔬 Under the hood (optional)**
When an injected signal updates, Angular marks only the components whose templates read that signal dirty, avoiding broad tree checks.

---

## Q21: What is the purpose of untracked inside an effect or computed signal?
*Commonly asked at: TCS, Accenture, Cognizant, Wipro*

**⚡ One-line answer**
**untracked()** means reading a signal's value without registering it as a reactive dependency in the current context.

**🗣️ Spoken answer (30–45 seconds)**
Reading a signal inside a **reactive context**, the active execution scope of an effect or computed, automatically registers it as a dependency. The **untracked()** function reads a signal's current value while excluding it from dependency tracking. This ensures updates to that signal will not trigger subsequent re-runs of the context, preventing a **circular dependency** loop. Wrapping diagnostic counter reads in `untracked()` prevented an analytics effect from re-firing whenever user preferences changed.

**🎯 Terms the interviewer listens for**
- ⭐ **untracked()** — reads signal values without establishing reactive dependency edges
- ⭐ **Reactive context** — execution scope tracking accessed signal dependencies dynamically
- ⭐ **Circular dependency** — recursive loop caused by reciprocal signal updates
- **Dynamic tracking** — automatically registering dependencies during branch execution
- **effect()** — EffectScheduler-driven reactive consumer executing side effects

**🧠 Memory hook**
untracked is like glancing at the wall clock while cooking without setting an alarm for every second.

**💻 Code**
```typescript
// ❌ Bad: effect re-runs whenever logCounter updates
effect(() => {
  console.log(this.user(), this.logCount());
});

// ✅ Good: reads logCount without tracking dependencies
effect(() => {
  console.log(this.user(), untracked(() => this.logCount()));
});
```

**⚠️ Likely follow-up**
*Question:* What happens if you mutate a signal inside an untracked block?
*Answer:* Mutating signals inside untracked does not prevent notification propagation down the graph; it only excludes reads from the current scope.

**📊 Quick comparison**
| Context | Normal Read | untracked() Read |
| :--- | :--- | :--- |
| `computed()` | Establishes dependency edge | Reads value without edge |
| `effect()` | Re-runs on signal change | Ignores signal change |

**🔬 Under the hood (optional)**
untracked temporarily sets the active reactive node context to null, reads the signal value, and restores the prior reactive context.

---

## Q22: Explain Deferrable Views (@defer) and their trigger conditions.
*Commonly asked at: Capgemini, Infosys, Deloitte, TCS*

**⚡ One-line answer**
**@defer** means a declarative template block that lazily loads component bundles based on specific trigger conditions.

**🗣️ Spoken answer (30–45 seconds)**
The **@defer** block introduces declarative code-splitting directly into Angular templates. It defers downloading and rendering heavy component chunks until configured triggers fire. Common triggers include **on viewport**, which loads chunks when their placeholder enters the visible screen via IntersectionObserver, and **on interaction**, which loads content upon click or keypress. Companion blocks like `@placeholder` and `@loading` handle intermediate states gracefully. Deferring below-the-fold analytics charts cut the initial route bundle by thirty-five percent on a reporting portal we maintained.

**🎯 Terms the interviewer listens for**
- ⭐ **@defer** — template block enabling declarative code-splitting for components
- ⭐ **on viewport** — loads deferred chunk when placeholder enters viewport
- ⭐ **on interaction** — triggers chunk loading upon user click or focus
- **@placeholder** — markup displayed before deferred loading begins
- **@loading** — template rendered while deferred JavaScript downloads

**🧠 Memory hook**
@defer is ordering dessert only after finishing dinner rather than crowding the table at the start.

**💻 Code**
```typescript
// ❌ Bad: heavy chart bundled into main route chunk
<app-heavy-chart [data]="metrics" />

// ✅ Good: heavy chart loaded when visible
@defer (on viewport) {
  <app-heavy-chart [data]="metrics" />
}
@placeholder {
  <div class="h-40">Loading chart...</div>
}
```

**⚠️ Likely follow-up**
*Question:* Why should you always pair @defer with a @placeholder block when using on viewport?
*Answer:* Without a placeholder, there is no rendered DOM element for the browser's IntersectionObserver to target, so viewport triggers fail to fire.

**📊 Quick comparison**
| Trigger | Condition to Load | Best For |
| :--- | :--- | :--- |
| `on viewport` | Enters browser visible area | Below-the-fold content |
| `on interaction` | Click or keydown on target | Modals, dropdown menus |
| `on hover` | Mouse enters target element | Tooltips, popovers |
| `on idle` | Browser thread becomes idle | Analytics, charts |

**🔬 Under the hood (optional)**
The compiler extracts inner components of @defer blocks into separate dynamic chunks, wiring native browser observers to invoke import().

---

## Q23: How do you implement global error handling in Angular?
*Commonly asked at: TCS, Cognizant, Wipro, Accenture*

**⚡ One-line answer**
**ErrorHandler** means an injectable class that intercepts all unhandled application exceptions for centralized logging and reporting.

**🗣️ Spoken answer (30–45 seconds)**
Angular routes uncaught exceptions through a built-in **ErrorHandler**, an injectable service whose default behavior prints errors to the console. To build enterprise error monitoring, developers extend or implement this class and override **handleError()** to parse stack traces, extract user context, and execute **centralized logging** to platforms like Sentry or Datadog. Register it in `app.config.ts` using **{ provide: ErrorHandler, useClass: AppErrorHandler }**. Adding a custom ErrorHandler in a SaaS portal routed unhandled async failures straight to Sentry with session context.

**🎯 Terms the interviewer listens for**
- ⭐ **ErrorHandler** — base class intercepting uncaught exceptions across applications
- ⭐ **handleError()** — method invoked when unhandled application errors occur
- ⭐ **Centralized logging** — forwarding captured errors to remote observability platforms
- **{ provide: ErrorHandler, useClass: AppErrorHandler }** — DI provider registration overriding the default handler in `app.config.ts`
- **Zone.js** — catches asynchronous task exceptions and routes to handler

**🧠 Memory hook**
A global ErrorHandler is a central security control room receiving alarms from every sensor across a building.

**💻 Code**
```typescript
// ❌ Bad: scattered try-catch blocks with no central logging
try { doWork(); } catch(e) { console.error(e); }

// ✅ Good: centralized global error handler registered via DI provider
@Injectable()
export class AppErrorHandler implements ErrorHandler {
  private readonly telemetry = inject(TelemetryService);
  handleError(err: unknown): void {
    this.telemetry.logException(err);
  }
}
// In app.config.ts:
// providers: [{ provide: ErrorHandler, useClass: AppErrorHandler }]
```

**⚠️ Likely follow-up**
*Question:* Why must you use inject() or an Injector manually inside a custom ErrorHandler?
*Answer:* ErrorHandler is instantiated before standard dependencies; injecting services directly in the constructor can cause circular dependency errors.

**📊 Quick comparison**
| Error Mechanism | Scope | Primary Purpose |
| :--- | :--- | :--- |
| `ErrorHandler` | Entire application | Uncaught crash telemetry |
| `HttpInterceptor` | HTTP network layer | 4xx/5xx network retries |
| `catchError()` | Specific RxJS stream | Local fallback values |

**🔬 Under the hood (optional)**
Zone.js catches errors originating in microtasks or DOM events, routing them through `ApplicationRef` to the registered `ErrorHandler` instance.

---

## Q24: Explain the difference between Renderer2 and direct ElementRef.nativeElement access.
*Commonly asked at: Infosys, Capgemini, Deloitte, TCS*

**⚡ One-line answer**
**Renderer2** means a platform-independent DOM abstraction preventing direct nativeElement access and security vulnerabilities.

**🗣️ Spoken answer (30–45 seconds)**
Directly accessing DOM nodes via **ElementRef** couples applications to browser engines, bypassing Angular sanitization and crashing during **Server-Side Rendering (SSR)** where native DOM objects do not exist. Conversely, **Renderer2** provides a platform-independent abstraction layer that safely executes operations like `setStyle` and `addClass` across browsers and server environments. Modern Angular prefers host property bindings over imperative manipulation. Replacing direct `nativeElement` styling with `Renderer2` resolved hydration crashes during an SSR migration we shipped.

**🎯 Terms the interviewer listens for**
- ⭐ **Renderer2** — service providing safe platform-independent DOM manipulation methods
- ⭐ **ElementRef** — wrapper holding a direct reference to nativeElement
- ⭐ **Server-Side Rendering (SSR)** — rendering Angular templates on Node.js servers
- **DomSanitizer** — cleans untrusted dynamic markup to prevent XSS
- **Host binding** — modern declarative alternative to manual DOM manipulation

**🧠 Memory hook**
Renderer2 is a universal remote control operating any TV model; nativeElement is rewiring the circuit board directly by hand.

**💻 Code**
```typescript
// ❌ Bad: direct DOM access breaks SSR compatibility
setElementColor(): void {
  this.el.nativeElement.style.color = 'red';
}

// ✅ Good: platform-safe mutation through Renderer2
setSafeColor(): void {
  this.renderer.setStyle(this.el.nativeElement, 'color', 'red');
}
```

**⚠️ Likely follow-up**
*Question:* What is the modern preferred alternative to using Renderer2 for host element styling?
*Answer:* Use the modern `host` property on the `@Component` decorator or host directives, avoiding programmatic DOM manipulation altogether.

**📊 Quick comparison**
| Approach | SSR Compatible | XSS Safety | Platform Agnostic |
| :--- | :--- | :--- | :--- |
| `Renderer2` | Yes | High | Yes |
| `nativeElement` | No | Low | No |

**🔬 Under the hood (optional)**
On the server, Angular swaps the browser renderer with a DOM emulation engine, so direct browser DOM references crash the process.

---

## Q25: How does Angular protect against Cross-Site Scripting (XSS) and when should you use DomSanitizer?
*Commonly asked at: Accenture, TCS, Cognizant, Persistent*

**⚡ One-line answer**
**Built-in sanitization** means Angular automatically escapes untrusted HTML bindings to block Cross-Site Scripting attacks.

**🗣️ Spoken answer (30–45 seconds)**
Angular provides automatic **XSS protection**, treating dynamic template values as untrusted by default. The compiler inspects bindings within a specific **security context** (HTML, style, URL, or resource URL) and automatically strips dangerous payloads from `[innerHTML]` bindings. Injecting **DomSanitizer** and calling **bypassSecurityTrustHtml()** **disables** Angular's sanitization entirely, so it is only safe *after* sanitizing untrusted markup with a library like **DOMPurify** (or using `[innerHTML]` / `sanitizer.sanitize(SecurityContext.HTML, ...)` directly). In a design-system portal, we sanitized rich SVG icons with DOMPurify before marking them trusted.

**🎯 Terms the interviewer listens for**
- ⭐ **DomSanitizer** — service offering explicit `sanitize()` and trust-bypass APIs
- ⭐ **Security context** — classification defining sanitization rules for HTML values
- ⭐ **XSS protection** — framework defense stripping malicious scripts from templates
- **bypassSecurityTrustHtml** — disables Angular HTML sanitization; safe only after DOMPurify or trusted server sanitization
- **Interpolation escaping** — encodes raw strings into safe entity representations

**🧠 Memory hook**
Angular sanitization is airport luggage screening; DomSanitizer bypass is opening the VIP lane only after external security clears the bag.

**💻 Code**
```typescript
// ❌ Bad: calling bypassSecurityTrustHtml on raw untrusted content creates an XSS hole
readonly unsafeHtml = computed(() => {
  return this.sanitizer.bypassSecurityTrustHtml(this.untrustedContent());
});

// ✅ Good: sanitize with DOMPurify before bypassing (or let [innerHTML] sanitize directly)
readonly safeHtml = computed(() => {
  const clean = DOMPurify.sanitize(this.untrustedContent());
  return this.sanitizer.bypassSecurityTrustHtml(clean);
});
```

**⚠️ Likely follow-up**
*Question:* What happens if an attacker injects a `<script>` tag into a regular `{{ value }}` binding?
*Answer:* Angular treats it as plain text and escapes it into harmless characters like `&lt;script&gt;`, so the browser never executes it.

**📊 Quick comparison**
| Binding Type | Default Security | Sanitizer Required |
| :--- | :--- | :--- |
| `{{ value }}` | Encoded as plain text | Never |
| `[innerHTML]` | Sanitized by context | Only if bypassing after DOMPurify |
| `[src]` | URL sanitized | Only for trusted dynamic URLs |

**🔬 Under the hood (optional)**
Angular's compiler maps bindings to contexts (`HTML`, `STYLE`, `SCRIPT`, `URL`, `RESOURCE_URL`). For HTML, Angular uses an inert DOM parser (`InertBodyHelper`) with a tag/attribute allowlist and an mXSS stabilization loop (never regex), while `SCRIPT` and `RESOURCE_URL` throw unless explicitly bypassed.

---

## Q26: What is Non-Destructive Hydration in modern Angular Server-Side Rendering?
*Commonly asked at: Deloitte, Infosys, Capgemini, TCS*

**⚡ One-line answer**
**Non-destructive hydration** means attaching event listeners to server-rendered DOM nodes without destroying and recreating them.

**🗣️ Spoken answer (30–45 seconds)**
Legacy SSR downloaded server-rendered HTML and immediately destroyed all DOM nodes to re-render client components, causing **DOM flickering** and lost form input. Modern Angular introduces **non-destructive hydration**, where the client traverses existing DOM structures, matches nodes to components, and attaches event listeners in place. It is enabled using **provideClientHydration()** in `app.config.ts`. Enabling non-destructive hydration on a storefront improved Largest Contentful Paint by forty percent and eliminated startup flicker.

**🎯 Terms the interviewer listens for**
- ⭐ **Non-destructive hydration** — attaches listeners to existing server-rendered DOM
- ⭐ **provideClientHydration()** — configures hydration providers during application bootstrap
- ⭐ **DOM flickering** — visual glitch caused by tearing down markup
- **Server-Side Rendering (SSR)** — generating HTML on the server for faster loading
- **Largest Contentful Paint (LCP)** — core web vital measuring visual load speed

**🧠 Memory hook**
Legacy hydration bulldozed a house to rebuild the same house; non-destructive hydration moves furniture into the existing house.

**💻 Code**
```typescript
// ❌ Bad: manual SSR bootstrap destroying markup
bootstrapApplication(AppComponent, {
  providers: []
});

// ✅ Good: enable non-destructive hydration in application config
bootstrapApplication(AppComponent, {
  providers: [provideClientHydration()]
});
```

**⚠️ Likely follow-up**
*Question:* What causes hydration mismatch errors in the console?
*Answer:* Hydration mismatches occur when client markup diverges from server HTML, commonly due to reading browser-only globals like window or localStorage.

**📊 Quick comparison**
| Hydration Mode | DOM Destruction | Visual Flash | Performance |
| :--- | :--- | :--- | :--- |
| **Legacy SSR** | Complete wipe and redraw | High flicker | Poor LCP |
| **Non-Destructive** | Reuses server DOM nodes | Zero flicker | Optimal LCP |

**🔬 Under the hood (optional)**
The server annotates DOM nodes with hydration IDs. On the client, Angular reconciles template instructions against these IDs.

---

## Q27: What is the difference between take(1), first(), and single() in RxJS?
*Commonly asked at: TCS, Wipro, Cognizant, Accenture*

**⚡ One-line answer**
**take(1)** means emitting the first item and completing, whereas first() and single() enforce strict count errors.

**🗣️ Spoken answer (30–45 seconds)**
These three operators take items from observable streams with distinct error policies. The **take(1)** operator emits the first value and completes immediately; if the stream completes empty, it completes cleanly without errors. The **first()** operator emits the first item matching a predicate, but throws an `EmptyError` if the stream completes without emitting. The **single()** operator asserts that exactly one item matches; if zero or more than one item emits, it throws (`EmptyError` or `SequenceError`). Using `take(1)` on a feature-flag stream captured startup configuration cleanly without hanging on future emissions.

**🎯 Terms the interviewer listens for**
- ⭐ **take(1)** — emits first value and completes without empty error
- ⭐ **first()** — emits first matching item but throws EmptyError if empty
- ⭐ **single()** — ensures exactly one item emits, throwing on count violations
- **EmptyError** — exception thrown when expected values fail to emit
- **Predicate function** — filter callback evaluating whether items match criteria

**🧠 Memory hook**
take(1) takes the first bus leaving; first() demands at least one bus runs; single() insists only one bus exists on the route.

**💻 Code**
```typescript
// ❌ Bad: single errors on multiple emitted items
items$.pipe(
  single()
).subscribe();

// ✅ Good: take(1) safely grabs first item
items$.pipe(
  take(1)
).subscribe();
```

**⚠️ Likely follow-up**
*Question:* When would you choose first() over take(1)?
*Answer:* Use first() when an empty stream represents an illegal application state that should fail loudly and trigger error boundaries.

**📊 Quick comparison**
| Operator | Zero Items | One Item | Multiple Items |
| :--- | :--- | :--- | :--- |
| `take(1)` | Completes | Emits & completes | Emits first & completes |
| `first()` | Throws `EmptyError` | Emits & completes | Emits first & completes |
| `single()` | Throws `EmptyError` | Emits & completes | Throws error |

**🔬 Under the hood (optional)**
take(1) decrements an internal counter and unsubscribes from the source observable synchronously upon receiving its first item.

---

## Q28: Explain host property bindings vs @HostBinding and @HostListener.
*Commonly asked at: Capgemini, Infosys, Deloitte, Cognizant*

**⚡ One-line answer**
**Host property** means component decorator metadata configuring host element bindings without legacy decorator boilerplate.

**🗣️ Spoken answer (30–45 seconds)**
Components and directives often manipulate their enclosing host DOM node. The legacy approach used the **@HostBinding** decorator to bind attributes to class properties and the **@HostListener** decorator to attach event handlers to methods. Modern Angular recommends declaring bindings inside the decorator **host property**, a metadata object centralizing class, style, and event bindings in one place. This improves compiler optimizations and code clarity. Moving tooltip directives to the `host` metadata property removed redundant class fields and simplified testing.

**🎯 Terms the interviewer listens for**
- ⭐ **host property** — decorator metadata object defining host bindings and listeners
- ⭐ **@HostBinding** — legacy decorator binding host attributes to class fields
- ⭐ **@HostListener** — legacy decorator binding host DOM events to methods
- **Host element** — the DOM container enclosing the component template
- **Host directives** — composes reusable behaviors onto host component elements

**🧠 Memory hook**
The host property is a component's nameplate on its front door, declaring rules clearly in one visible place.

**💻 Code**
```typescript
// ❌ Bad: scattered legacy decorators bloating class
@HostBinding('class.active') isActive = true;
@HostListener('click') onClick() {}

// ✅ Good: clean centralized host metadata property
@Component({
  host: {
    '[class.active]': 'isActive()',
    '(click)': 'onClick()'
  }
})
export class ModernCardComponent {}
```

**⚠️ Likely follow-up**
*Question:* Can you use signal expressions inside the host metadata property?
*Answer:* Yes. Angular evaluates signal calls like `'[class.active]': 'isActive()'` reactively, updating host element classes automatically.

**📊 Quick comparison**
| Approach | Syntax Location | Class Clutter |
| :--- | :--- | :--- |
| **host property** | Inside decorator metadata | Zero extra fields |
| **@HostBinding** | Decorator on class properties | High class boilerplate |
| **@HostListener** | Decorator on class methods | Method wrapper bloat |

**🔬 Under the hood (optional)**
The compiler parses the host metadata object into instruction nodes, applying updates during the component's host binding execution phase.

---

## Q29: What are component input transforms like booleanAttribute and numberAttribute?
*Commonly asked at: TCS, Accenture, Wipro, HCL*

**⚡ One-line answer**
**Input transforms** are built-in coercion functions that parse raw HTML attribute strings into booleans or numbers automatically.

**🗣️ Spoken answer (30–45 seconds)**
When consumers pass unbracketed attributes like `disabled` in HTML templates, browsers provide them as empty strings. Historically, developers wrote verbose getters and setters for type coercion. Angular modernizes this with an **input transform**, a function parsing incoming values before assigning them to inputs. Built-in helpers like **booleanAttribute** parse presence flags to booleans, while **numberAttribute** parses numeric strings cleanly. Applying `booleanAttribute` transforms across our button and badge primitives eliminated repetitive setter boilerplate.

**🎯 Terms the interviewer listens for**
- ⭐ **booleanAttribute** — coerces attribute presence or string values to booleans
- ⭐ **numberAttribute** — coerces string attribute inputs into numeric values
- ⭐ **Input transform** — function converting raw template bindings before signal assignment
- **Coercion boilerplate** — verbose getters and setters written for type parsing
- **HTML attribute binding** — passing unbracketed string values into component inputs

**🧠 Memory hook**
An input transform is a universal electrical adapter converting foreign wall plug voltages automatically into your device's voltage.

**💻 Code**
```typescript
// ❌ Bad: verbose getter/setter for boolean coercion
private _disabled = false;
@Input() set disabled(v: any) {
  this._disabled = v === '' || !!v;
}

// ✅ Good: built-in transform on modern signal input
readonly disabled = input(false, {
  transform: booleanAttribute
});
```

**⚠️ Likely follow-up**
*Question:* What does booleanAttribute('') return when passing an empty attribute flag?
*Answer:* It returns true, adhering to standard HTML boolean attribute semantics where the mere presence of an attribute implies true.

**📊 Quick comparison**
| Transform Function | Input Value `""` | Input Value `"123"` | Fallback on NaN |
| :--- | :--- | :--- | :--- |
| `booleanAttribute` | `true` | `true` | N/A |
| `numberAttribute` | `NaN` | `123` | Configurable fallback |

**🔬 Under the hood (optional)**
Transforms execute during property binding evaluation, converting raw attribute values before storing them in the signal node.

---

## Q30: Why is shareReplay(1) dangerous without refCount true?
*Commonly asked at: Cognizant, Infosys, Deloitte, TCS*

**⚡ One-line answer**
**shareReplay(1)** means multicasting and caching streams, but without refCount true it retains subscriptions forever, leaking memory.

**🗣️ Spoken answer (30–45 seconds)**
The **shareReplay(1)** operator multicasts an observable and caches its latest emission for late subscribers. On long-lived streams (like WebSockets or route events) that never complete, omitting **refCount: true** causes **subscription retention**, keeping the upstream connection alive forever even after all components destroy. (Note that single-shot `http.get` calls complete automatically, though uncancelled in-flight calls can still linger.) Importantly, in RxJS 7, once a source **completes**, `shareReplay({ bufferSize: 1, refCount: true })` keeps the completed `ReplaySubject` buffer and does **not** re-fetch on new subscribers—use `share({ connector: () => new ReplaySubject(1), resetOnComplete: true, resetOnRefCountZero: true })` if re-fetching is needed. Adding `refCount: true` to a shared live notification stream prevented silent leaks across route transitions.

**🎯 Terms the interviewer listens for**
- ⭐ **shareReplay(1)** — multicasts and caches latest emissions for late subscribers
- ⭐ **refCount: true** — unsubscribes from active sources when subscriber count drops to zero
- ⭐ **Subscription retention** — keeping long-lived upstream streams active indefinitely in memory
- **Multicast stream** — shares a single execution among multiple downstream observers
- **Memory leak** — unreleased resource references preventing garbage collection cleanup

**🧠 Memory hook**
shareReplay without refCount on a live stream is leaving the garden hose running after everyone has finished watering their plants.

**💻 Code**
```typescript
// ❌ Bad: live stream stays subscribed forever after all components unmount
readonly liveAlerts$ = this.ws.alerts$.pipe(
  shareReplay(1)
);

// ✅ Good: refCount disconnects live stream when zero subscribers remain
readonly liveAlerts$ = this.ws.alerts$.pipe(
  shareReplay({ bufferSize: 1, refCount: true })
);
// Note: for HTTP re-fetching after completion, use share({ connector: () => new ReplaySubject(1), resetOnComplete: true, resetOnRefCountZero: true })
```

**⚠️ Likely follow-up**
*Question:* Why does shareReplay default to refCount false, and does refCount true re-fetch after HTTP completion?
*Answer:* It defaults to false so shared caches stay hot across subscriber gaps. In RxJS 7, even with `refCount: true`, once a source like `http.get()` completes, the `ReplaySubject` buffer persists and does not re-fetch; use `share()` with `resetOnComplete: true` if re-fetching is desired.

**📊 Quick comparison**
| Configuration | Unsubscribes Live Source on Zero Consumers | Re-Executes After Completion |
| :--- | :--- | :--- |
| `shareReplay(1)` | No (Permanent leak risk on live streams) | Never (Caches forever) |
| `shareReplay({ bufferSize: 1, refCount: true })` | Yes (Unwires active stream) | Never in RxJS 7 (Completed `ReplaySubject` persists) |
| `share({ connector: () => new ReplaySubject(1), resetOnComplete: true, resetOnRefCountZero: true })` | Yes | Yes (Re-subscribes on new consumer) |

**🔬 Under the hood (optional)**
When refCount is true, an internal subscriber reference counter tracks active observers, triggering source disposal when the count reaches zero.

---

## Summary Cheatsheet: Modern Angular Anti-Pattern vs Clean Pattern

| Scenario | ❌ Anti-Pattern | ✅ Modern Senior Clean Pattern |
| :--- | :--- | :--- |
| **State management** | BehaviorSubject with manual unsubscriptions | Signal state with `computed` derivations |
| **Component dependencies** | Monolithic `SharedModule` dumping ground | Standalone components with explicit `imports` |
| **Template control flow** | `*ngIf`, `*ngFor` with `trackBy` class methods | `@if`, `@for (...; track id)`, `@defer` |
| **Component communication** | `@Input()` with `ngOnChanges` dirty checking | `input()`, `output()`, and `model()` signals |
| **DOM queries** | `@ViewChild` with static flag ambiguities | Modern `viewChild()` and `contentChild()` signals |
| **Stream cancellation** | Nested subscriptions without teardown | `takeUntilDestroyed()` or `toSignal()` |
| **HTTP Interceptors** | Class-based `HTTP_INTERCEPTORS` multi-token | Composable functional `HttpInterceptorFn` |
| **Route Guards** | Class-based `CanActivate` interfaces | Lightweight functional `CanActivateFn` with `UrlTree` |

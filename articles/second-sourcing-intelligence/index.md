# From Second Sourcing to the Commoditization of Intelligence: Can AI Sustain a Monopoly?

*ISAs, AI, and the next cycle of value capture*

*Research and strategic management report | 20 December 2026*

## Executive summary

The history of semiconductor second sourcing provides an unusually useful framework for thinking about artificial intelligence. In the semiconductor industry of the 1970s and early 1980s, buyers often cared not merely that a component was available from two distributors or fabricated in two plants, but that two independent suppliers could deliver sufficiently interchangeable parts. The economic purpose was broader than continuity of supply: second sourcing constrained the supplier’s ability to exploit customer-specific investments after a design win. This is the classic hold-up problem. Once the buyer has sunk engineering effort into a component, an incumbent supplier may acquire ex post bargaining power even if the market was competitive ex ante. Transaction-cost economics and the later switching-cost literature formalize this mechanism.

The Intel–AMD history illustrates both sides of the economics. Intel initially had strong incentives to encourage second sourcing because customers wanted supply assurance and Intel wanted the 8086 architecture to become a standard. Intel and AMD entered a technology-exchange agreement in 1982 under which each could acquire the ability to become an alternate source for products of the other; the California Supreme Court's later account states explicitly that Intel approached AMD because Intel needed another producer for the 8086 and hoped to establish the architecture as a market standard. By the mid-1980s, however, Intel wanted the 80386 to be sole-sourced. The same court record describes Intel as deciding to frustrate the exchange agreement while concealing its sole-source strategy because Intel feared disclosure might restrict the 386's market. Intel executives' oral histories independently describe IBM's emphasis on multisourcing and Intel's eventual success in "staving it off" for the 386.

This historical episode maps closely onto Joseph Farrell and Nancy Gallini's theory of second sourcing. A monopolist selling a new technology can rationally invite future competition because customers anticipating ex post exploitation may otherwise refuse to incur adoption-specific setup costs. Second sourcing becomes a commitment not to hold adopters up. Andrew Dick adds a distinct efficiency rationale: second sourcing can pool capacity, accommodate uncertain demand, reduce stockout risk and sometimes lower total production costs and prices. These are complementary explanations—one about commitment and bargaining, the other about productive efficiency.

The modern CPU market makes clear, however, that "second source" must be defined by layer. x86 has more than one major independent implementation, but an Intel Xeon and AMD EPYC are not pin-compatible substitutes in the old commodity-component sense. Arm allows many independent chip vendors and architecture licensees, but Arm itself remains the commercial licensor of the Arm ISA and receives license fees and, under most arrangements, per-chip royalties. RISC-V removes the proprietary ISA-licensor layer entirely: RISC-V International states that the ISA is an open standard, free to implement without ISA royalties, while implementations may themselves be proprietary or open. Smaller proprietary architectures such as Infineon's TriCore, Cadence's Xtensa and Synopsys's ARC illustrate yet another structure in which the architecture, implementation technology and tool ecosystem remain under a particular firm's control.

The central implication is that interchangeability, not supplier count, governs bargaining power. Two suppliers are weak protection if switching between them requires a two-year requalification program. Conversely, a formally single-source product can have weak pricing power if a customer can cheaply recreate, translate or substitute the functionality.

AI may radically alter this equation. Large language models are increasingly able to translate code, repair incompatibilities and assist software migration. Yet present evidence is far from showing that architecture lock-in has disappeared. A 2025 ACL benchmark of environment migration found an average pass@1 of only 26.5% across seven LLMs, with the best model at 43.84%; specialized work on compiler translation and HPC translation has shown much stronger results in constrained settings, including over 91% behavioral accuracy in one C-to-x86 research system and measurable gains in C++↔CUDA translation. GPU-portability research likewise finds that SYCL, HIP, Kokkos and related approaches can achieve strong portability, but performance portability is workload- and implementation-dependent.

The economically important possibility is therefore not that AI instantly makes every ISA interchangeable. It is that AI reduces the engineering cost of creating interchangeability. This report calls that **synthetic second sourcing**: the buyer creates a credible alternative by using AI-assisted translation, redesign, testing and verification rather than requiring two vendors to manufacture the same design.

The same logic applies recursively to AI itself. An enterprise with subscriptions to several AI providers does not necessarily have second sourcing. Genuine AI second sourcing has at least four distinct layers: the model, the inference operator, the surrounding agent/harness/tool stack, and ultimately the ability to train or adapt substitute models. An open-weight model can be operated by multiple inference providers and self-hosted, but open weights are not synonymous with open-source AI; the Open Source Initiative's definition requires broader freedoms and access to the preferred form for modification, including relevant code and data information.

The report's central conclusion is more nuanced than "intelligence becomes a commodity." There is currently no empirical or theoretical basis for asserting either that raw intelligence must converge to a commodity or that one actor can sustain a permanent monopoly over it. What can be said more rigorously is that observed LLM capability is multidimensional and depends on training data, architecture, optimization, post-training, inference-time search, verification, tool access, context, memory and compute. Scaling studies show predictable improvement in some dimensions; other research shows that performance gaps across populations and tasks can converge, remain mixed, or diverge. Frontier model rankings also remain jagged: no single scalar measure exhaustively characterizes "intelligence," and benchmark contamination and saturation make apparent convergence difficult to interpret.

There is nevertheless evidence consistent with commoditization pressure. Algorithmic advances have historically reduced the compute needed to reach a given language-model performance level at a rapid rate; one study estimates a halving about every eight months over its 2012–2023 sample, although compute growth contributed even more to total progress. Open-weight models have at times approached closed-model performance closely, though the gap has also reopened: Stanford's 2026 AI Index reported a 3.3% Arena gap between the top closed and open models as of March 2026, while Epoch estimated that leading open-weight models had lagged the closed frontier by an average of about four months since January 2026. Those observations argue against assuming either inevitable convergence or durable divergence.

Recursive self-improvement does not settle the monopoly question. A positive feedback loop in which AI accelerates AI research can generate rapid capability growth, and a December 2026 economic model from Jones and coauthors finds scenarios with substantial acceleration when AI-augmented research input outweighs the increasing difficulty of finding new ideas. But acceleration is not equivalent to permanent divergence. If research returns diminish, bottlenecks become physical or experimental, knowledge diffuses, and followers also acquire improving AI systems, a first mover could reach a common resource frontier earlier without owning it indefinitely. Conversely, a temporary capability lead could be converted into durable control over compute, fabs, energy, distribution, proprietary data, talent, standards or capital. In that case the durable monopoly would be enabled by intelligence but located in complementary scarce assets.

For senior management, the actionable principle is therefore not "assume AI is a commodity." It is: design the enterprise so that intelligence can become substitutable without requiring the enterprise to predict whether it will. Own the specifications, data, memory, acceptance tests, authorization layer and workflow state; separate those assets from any particular model; maintain a model qualification process analogous to semiconductor component qualification; and measure the actual cost and elapsed time required to move a production workload to an independent model and inference stack. That migration cost—not the number of vendors on a procurement spreadsheet—is the relevant measure of AI supplier power.

## Second sourcing, hold-up and the transfer of economic rents

The semiconductor second-source system arose in an environment in which the cost of choosing a component could become highly relationship-specific. A computer manufacturer that qualified a processor, wrote low-level software, designed boards, developed diagnostics, documented service procedures and committed a product line could discover that an initially competitive component market had become, after design-in, a bilateral bargaining relationship. Klein, Crawford and Alchian's classic analysis of appropriable quasi-rents describes exactly the general structure: specific investments create value that can be appropriated after contracting, making ex post opportunism economically relevant.

Klemperer's later switching-cost model reaches a related result from industrial organization. Customers partially locked into a supplier have less elastic demand in later periods, so firms may charge more once market share has been established; firms can rationally compete aggressively up front because an installed customer base becomes more valuable later. Farrell and Klemperer's later synthesis emphasizes that incompatibility and switching costs can create lucrative ex post market power even where ex ante competition was vigorous.

This distinction is essential because low introductory prices are not evidence of weak long-run supplier power. A supplier can rationally subsidize adoption precisely because adoption creates future lock-in. The semiconductor history and the modern AI platform market should therefore be analyzed over the customer lifecycle rather than by today's unit price.

A compact stylized model makes the mechanism explicit. Let:

```
P_I  = incumbent supplier's price
P_A  = effective price of the best alternative
S    = one-time switching cost
Q    = units expected during the decision horizon
ΔV   = difference in customer value delivered by incumbent versus alternative
```

Ignoring uncertainty, financing and bargaining structure, an incumbent can potentially remain economically preferred while:

```
P_I − P_A  ≲  S/Q + ΔV
```

The term `S/Q` is the incumbent's switching-cost umbrella. It is not a prediction of the price a monopolist will actually charge; negotiation power, capacity constraints and competition for future business matter. But it identifies the economic rent that customer-specific dependence makes available.

Suppose two processors each cost their supplier $100 per unit to produce. Alternative B would normally sell for $130. A customer buying one million units would incur $40 million to port software, redesign boards and requalify the system. Even if the processors delivered equal value, supplier A could theoretically charge up to roughly $170 before migration becomes cheaper:

```
130 + 40,000,000 / 1,000,000 = 170
```

If AI-assisted migration reduces the switching project from $40 million to $4 million, the umbrella falls from $40 to $4 per chip. Nothing about supplier A's silicon has changed. Its ability to extract value has changed because the buyer's outside option became credible.

This is the appropriate lens for interpreting the Intel–AMD episode. The 1982 agreement was not simply an act of generosity by Intel. The court record states that Intel wanted another producer of the 8086 and wanted the iAPX architecture to become the market standard. Intel oral-history participants likewise describe a world in which customers strongly valued second sources and Intel deliberately established systematic exchange arrangements with AMD.

By the 386 generation the economics had changed. The California Supreme Court's factual summary of the arbitration record says Intel became "anxious to be the sole source" for the 80386 and decided beginning in mid-1984 to stop taking AMD products needed to sustain the reciprocal arrangement. The record also says Intel did not want the sole-source plan public because it feared doing so could limit the 386 market. That episode is unusually close to Farrell and Gallini's theoretical mechanism: customers value assurance against future exploitation most strongly while deciding whether to adopt; once an architecture is entrenched, the supplier's incentive to maintain that assurance can decline.

Farrell and Gallini formalize the paradox: a new-product monopolist can increase its own profit by licensing a competitor when customers must make substantial setup investments, because competition in the post-adoption market constitutes a credible commitment against future monopolistic exploitation. Dick's model reaches a separate result: production pooling under demand uncertainty can reduce stockouts and sometimes costs and prices, and his semiconductor data were consistent with those predictions.

The managerial synthesis is therefore:

| Function of second sourcing | What it protects against | Mechanism |
|---|---|---|
| Supply assurance | Fab failure, yield problems, capacity shortage | Independent production capacity |
| Price discipline | Opportunistic ex post price increases | Credible alternative purchase source |
| Road-map discipline | Supplier discontinuation or strategic withdrawal | Ability to migrate future purchases |
| Adoption assurance | Fear of becoming captive after design-in | Ex ante commitment to competition |
| Capacity efficiency | Demand uncertainty and stockouts | Shared production capability |
| Bargaining leverage | Supplier appropriation of buyer-specific rents | Improved buyer outside option |

These functions are separable. A supplier with three fabs gives manufacturing redundancy but not necessarily price competition. Two nominal suppliers using the same foundry reduce some design dependence but can share a physical bottleneck. Two incompatible products may offer long-term technological alternatives while providing almost no short-term procurement leverage. Second sourcing is therefore better viewed as a vector of substitutability than a yes/no property.

This also sharpens the distinction between value creation and rent extraction. If a processor is genuinely faster, uses less energy or enables a better product, charging more can reflect additional value creation. If the premium exists because the customer would incur $40 million merely to escape an otherwise equivalent supplier, the premium is at least partly associated with switching-cost rent. In practice, observed gross margin usually contains both and cannot be decomposed from accounting data alone.

A useful procurement metric is therefore the credible alternative cost:

```
CAC = C_migration + C_qualification + C_performance gap + C_operational risk
```

The supplier's strategic pricing power rises with CAC, not simply with market share. AI matters because it may compress several of these terms simultaneously.

## ISA governance and the hierarchy of substitutability

ISA markets show why conventional "two suppliers" language is too crude. The relevant hierarchy runs from abstract instruction-set rights down through cores, chips, boards, fabrication, toolchains and software.

An ISA is a hardware–software contract specifying architecturally visible behavior. Arm describes its architecture this way and licenses architecture specifications to partners. Its business model distinguishes Technology License Agreements, under which customers license Arm-designed CPU technology, from Architecture License Agreements, under which a licensee may build its own customized Arm-compatible CPU implementation. Arm's public filing states that it receives fixed license payments and royalties on substantially all chips shipped under its licensed technology.

RISC-V separates the standard from implementations more radically. RISC-V International states that the ISA is an open standard with a permissive license, that there is no fee to use the ISA, and that implementers may build either proprietary or open-source implementations. It explicitly distinguishes an open standard from an open-source processor implementation.

x86 occupies a different position. Intel and AMD maintain substantial patent cross-licensing arrangements; AMD's 2009 SEC filing describes a nonexclusive royalty-free cross-license covering broad semiconductor-related patent rights during the agreement's capture period. That does not make x86 an open ISA in the RISC-V sense, nor does it create unrestricted entry for arbitrary CPU designers.

Smaller proprietary architectures reinforce the variety of governance structures. Infineon develops the TriCore ISA for its AURIX family, Cadence sells configurable Xtensa processors, and Synopsys licenses ARC processor IP built around ARC instruction-set families. These ecosystems can offer substantial customization but do not provide the unrestricted implementation rights of RISC-V.

The resulting structure is better represented as a stack:

```
                    WHERE CAN LOCK-IN RESIDE?

              Application / business workflow
                         │
              Libraries and middleware
                         │
                Compiler / toolchain
                         │
            Operating system / firmware
                         │
             Instruction-set architecture
                         │
                 CPU core design
                         │
                SoC / chip product
                         │
           Package / board / platform
                         │
                Foundry / process
                         │
            Equipment / materials / energy
```

A customer can have competition at one layer and monopoly exposure at another.

The key distinctions are:

| Architecture model | ISA implementation rights | Multiple CPU implementations? | ISA owner can levy architecture rents? | Physical chips interchangeable? |
|---|---|---|---|---|
| x86 | Restricted/proprietary ecosystem | Yes, principally Intel and AMD | Not an open licensing market | Generally no |
| Arm | Licensed by Arm | Yes, Arm cores and architecture-licensee designs | Yes | Generally no |
| RISC-V | Open, royalty-free ISA | Unrestricted in principle | No proprietary ISA toll | Generally no |
| Proprietary embedded ISA | Controlled by vendor/licensor | Varies | Typically yes | Often limited |

The last column is crucial. Software compatibility does not imply procurement interchangeability. AMD and Intel processors can run much of the same x86 software, but platform choice can differ in sockets, firmware, motherboard design, validation and performance characteristics. Arm processors can share an ISA while differing profoundly in SoC peripherals, firmware interfaces and implementation behavior. RISC-V's open ISA removes one legal layer of dependency but does not automatically create a pin-compatible second chip, a second foundry or a second high-performance core.

The economic consequence is that RISC-V commoditizes one layer—the right to implement the ISA—not the entire processor stack. A company can still build a proprietary RISC-V core, surround it with proprietary acceleration IP, fabricate it at a scarce advanced foundry and develop a difficult-to-replace software environment. The open ISA narrows the domain in which rents can be extracted; it does not abolish rents.

Arm presents the almost inverse strategic architecture. It encourages substantial downstream competition among licensees while retaining the central licensing layer. This can be highly attractive because competition among Qualcomm, MediaTek, Apple, Ampere and others can expand the architecture's ecosystem without requiring Arm itself to manufacture every chip. The precise profitability of that model changes over time, but the structural point follows directly from Arm's licensing arrangements: competition below the architecture owner can strengthen the architecture owner's position rather than weaken it.

This suggests four increasingly strong meanings of "second source":

1. **Capacity second source:** another plant can manufacture the same design.
2. **Product second source:** another vendor supplies an interchangeable component.
3. **Architectural second source:** another implementation can run the relevant software with manageable integration work.
4. **Specification sovereignty:** the customer or ecosystem possesses durable rights to create another implementation without permission from the incumbent.

RISC-V strongly addresses the fourth. Traditional semiconductor second sourcing targeted the second. Modern cloud and CPU procurement often settles for the third. AI could make the distance between the third and second much smaller by reducing migration engineering.

That is the strategically important possibility: AI can change the economic meaning of compatibility without changing the formal architecture rights.

## AI-assisted porting as synthetic second sourcing

The strongest version of the claim—"AI makes ISA lock-in irrelevant"—is not supported by current evidence. The weaker version—"AI can lower the engineering component of switching cost enough to materially change bargaining power"—is both technically plausible and increasingly measurable.

Contemporary LLMs can translate source code, repair environment incompatibilities and generate assembly or accelerator kernels, but performance varies sharply with task structure. CODEMENV, an ACL 2025 benchmark specifically designed around migration across software environments, evaluated 922 cases from 19 Python and Java packages and found an average pass@1 of 26.5% across seven LLMs, with the best model at 43.84%. That is useful assistance, not autonomous migration at industrial reliability.

More constrained translation tasks show how much better results can become when the problem admits objective verification. A 2024 EMNLP study training a 13B model with compiler semantics for C-to-x86 translation reported behavioral accuracy above 91%, materially outperforming GPT-4 Turbo in that setting. CodeRosetta, presented at NeurIPS 2024, reported higher translation and compilation metrics than general-purpose closed models on C++/CUDA and Fortran/parallel-C++ tasks. These results do not establish that LLMs can replace industrial compilers; they show that specialized models plus executable semantics can substantially improve translation reliability.

The crucial enabler is verification. A translated financial memo can be difficult to prove equivalent. A translated software component may be subjected to unit tests, integration tests, differential testing, fuzzing, formal verification, performance profiling and hardware-in-the-loop testing. The more objective the acceptance function, the easier it is to turn generative AI into a reliable search process rather than trusting a single generated answer.

This leads to a useful decomposition:

```
Synthetic sourcing capability
    = generation × verification × integration automation
```

If any factor is near zero, the overall ability to substitute suppliers remains weak. This is why advances in AI-generated code alone are not enough.

CUDA illustrates the same issue at a more commercially important layer. NVIDIA describes CUDA not merely as syntax but as a platform comprising the programming model, compiler, runtime, optimized libraries, debugging tools and associated development environment. That breadth is what makes switching costs potentially larger than rewriting kernel syntax.

Alternative portability layers already demonstrate that the problem is not absolute. A 2025 comparative study of CUDA, HIP, Kokkos, RAJA, OpenMP, OpenACC and SYCL found meaningful cross-platform portability but no guarantee of uniformly strong performance portability across NVIDIA and AMD GPUs. Other published work on SYCL has reported near-native performance for particular scientific workloads when appropriate design choices are used, while also documenting additional development effort and hardware-dependent variation.

AI could reduce this gap by automating three traditionally expensive activities:

- **Semantic migration.** Rewrite provider-specific code to a portable abstraction or directly to another accelerator environment.
- **Optimization.** Recover the performance lost when moving from vendor-specific primitives to a different memory hierarchy, vector width, communication fabric or library implementation.
- **Qualification.** Generate and run tests, differential comparisons and performance experiments until the alternative meets an acceptance envelope.

The economically relevant unit is therefore not "lines of code translated" but cost to qualified equivalence.

A stylized enterprise equation is:

```
C_switch
    = C_rewrite + C_debug + C_performance tuning
    + C_verification + C_certification + C_downtime/risk
```

AI may compress the first four significantly. It may compress certification more slowly because regulators, safety cases and accountability requirements can impose process constraints even when the technical artifact is correct. It cannot erase workload-specific physical disadvantages: a processor with insufficient memory bandwidth, interconnect or numerical support does not become equivalent merely because software is ported.

This yields the concept of synthetic second sourcing:

> A buyer has a synthetic second source when it possesses enough automated engineering and verification capability to convert an independently supplied but non-interchangeable technology into an economically acceptable substitute within the time and cost window relevant to negotiations.

That is stronger than "we could rewrite this someday" and weaker than pin-compatible dual sourcing.

The bargaining effect can be modeled with an option-value framework. Suppose an incumbent charges an annual premium *R* above the economic cost of the best alternative because migration is costly. The enterprise spends *M* per year maintaining portability tooling, tests and an intermittently qualified alternative. Let *p* be the annual probability that the enterprise must actually exercise the alternative for commercial or supply reasons, and *L* the loss avoided if switching is needed.

The expected annual value of synthetic second sourcing is approximately:

```
V_option ≈ ΔR + pL − M
```

where `ΔR` is the incumbent rent reduction created merely by the credible threat of switching.

The important term is `ΔR`. A second source can be valuable without being used. That is exactly why maintaining an apparently redundant architecture, model provider or accelerator stack can have positive return.

The strongest counterargument is that AI may benefit incumbent suppliers equally. NVIDIA can use AI to optimize CUDA, Arm can use AI to improve its toolchain, and proprietary vendors can automate migration into their platforms as quickly as customers automate migration out. That is correct. AI does not mechanically favor buyers. What it changes is the relative importance of accumulated human engineering effort. If a moat rests primarily on "it would take 5,000 engineer-years to reproduce this integration," AI threatens it more directly than a moat resting on scarce HBM supply, process technology or regulatory rights.

The effect on market power therefore depends on which side's formerly scarce complement becomes automated faster.

## Second sourcing artificial intelligence itself

If AI becomes the mechanism by which enterprises defeat lock-in elsewhere, dependence on a single AI supplier becomes strategically unusual. A firm that uses one AI platform to port software, replace SaaS products, design hardware and automate professional services could reduce dozens of vendor dependencies while creating one deeper dependency at the coordination layer.

The first management error is to define AI second sourcing as "we have accounts with OpenAI, Anthropic and Google." Supplier plurality is not substitutability.

AI dependence exists on at least four separable layers:

| Layer | Object that must be substitutable | Example lock-in mechanism |
|---|---|---|
| Model | Cognitive behavior/capability | Model-specific strengths, prompting, safety behavior |
| Inference | Execution of a chosen model | API, hosting, accelerator, regional availability |
| System/harness | Tools, agents, memory, context | Proprietary tool APIs, workflow state, orchestration |
| Training/adaptation | Ability to create future substitutes | Weights, data, fine-tuning methods, compute and talent |

An open-weight model materially improves the second layer because the same weights can potentially be self-hosted or operated by multiple providers. But it does not automatically solve the fourth. OSI's Open Source AI Definition explicitly distinguishes genuine open-source freedom from weight availability and requires access to the preferred form for modification, including relevant training code and data information. Thus open weights are closer to a portable binary than to a complete reproducible production process.

This distinction is analogous to semiconductors:

```
SEMICONDUCTOR                              ARTIFICIAL INTELLIGENCE

ISA specification        <------>          Model behavior/interface
CPU core RTL             <------>          Model weights/architecture
Foundry                   <------>          Inference operator
Board/platform            <------>          Agent runtime/harness
Firmware/drivers          <------>          Tools/connectors/memory
Qualification suite       <------>          Enterprise evaluations
Design capability         <------>          Training/fine-tuning capability
```

In both cases, ownership of the specification is different from ownership of the implementation, and implementation access is different from the capability to reproduce it.

Portable interfaces help, but they are insufficient by themselves. Model Context Protocol, for example, standardizes interactions between AI applications and external resources and tools, reducing one class of integration friction. A standard protocol can make tool connectivity more portable, but it cannot guarantee that two models use those tools with equivalent judgment or reliability.

For AI, therefore, acceptance tests become the functional equivalent of component qualification. NIST's AI RMF emphasizes test, evaluation, verification and validation throughout deployment, including objective and repeatable processes and context-specific reliability. NIST's 2026 ARIA evaluation manual similarly treats evaluation as a combination of model testing, red teaming and user testing rather than a single benchmark score.

An enterprise should define a workload in terms of outcomes:

```
A(m, w) = 1    if model m meets workload w's acceptance envelope
        = 0    otherwise
```

where the envelope may include correctness, latency, cost, security, privacy, deterministic constraints, human escalation rate and failure severity.

The existence of a second source is then not "model B has a similar benchmark score." It is:

```
A(m1, w) = A(m2, w) = 1
```

and the switching cost between them is below a management-defined threshold.

This changes AI procurement profoundly. The enterprise's most strategically valuable AI assets become:

- its representative evaluation corpus;
- its ground-truth acceptance criteria;
- its business data and persistent memory;
- its authorization and tool layer;
- its workflow definitions;
- and its ability to rerun qualification against another model.

Those assets should remain enterprise-owned where practical. NIST's current guidance strongly supports context-specific testing because benchmark results do not automatically generalize to deployment conditions, and recent benchmark failures reinforce that lesson. OpenAI stopped using SWE-bench Verified for frontier evaluation in 2026 after finding substantial flawed tests in an audited subset and evidence of benchmark exposure among frontier models. NIST has likewise emphasized that benchmark accuracy and generalized accuracy are distinct statistical quantities.

There is also an important distinction between frontier second sourcing and commodity-workload second sourcing. Some tasks may be executable only by the best available model at a particular moment, leaving the buyer temporarily dependent. But as other models cross the task's acceptance threshold, the work becomes contestable even if the frontier leader remains objectively better.

This produces a threshold effect:

```
Capability
   ^
   |                Model A
   |              /
   |             /        Model B
   |------------/--------/------ Enterprise acceptance threshold
   |          /        /
   |         /        /        Model C
   |        /        /       /
   +---------------------------------> Time

Before B crosses the threshold:
A has practical monopoly power for this workload.

After B crosses:
A may remain "more intelligent," but the workload is competitive.
```

This distinction is central to the monopoly question. A model does not need to equal the best model globally to destroy its monopoly. It only needs to become an adequate substitute for the buyer's marginal workload.

Empirical evidence in 2025–2026 is consistent with both convergence and persistent frontier differentiation. Stanford's 2026 AI Index found the leading closed model ahead of the leading open model on its Arena-based comparison, but by only a few percent; Epoch estimated a roughly four-month average lag for top open-weight models over part of 2026. At the same time, task-level gaps remain highly uneven, and current aggregate rankings can conceal substantial specialization.

Thus the right enterprise strategy is portfolio portability, not an ideological commitment to closed or open models.

## Can raw intelligence itself sustain a monopoly?

This is the hardest question because the term "raw intelligence" is underspecified.

Current LLMs do not possess a single directly measurable scalar called intelligence. Their observable competence reflects several interacting components:

```
effective capability
    = f(representations, training data, inductive bias, optimization,
        post-training, reasoning/search, memory, tools, verification,
        compute, information access)
```

A model can dominate another on one dimension and lose on another. Stanford's 2026 AI Index highlights this "jagged frontier": models can perform at extraordinarily high levels on some mathematics and science tasks while remaining unexpectedly weak on apparently simpler perceptual or agentic tasks. Benchmark reliability issues further complicate claims about global superiority.

It is therefore useful to separate four concepts.

**Theoretical computability.** Whether a function can in principle be computed.

**Computational complexity.** The amount of time, memory, communication or other resources needed.

**Algorithmic efficiency.** How effectively a particular system approaches a solution under a resource budget.

**Practical capability.** Whether a deployed system can solve the task with sufficient reliability, latency and cost.

These are not equivalent.

A theoretically universal computer can implement any computable algorithm given adequate resources, but that does not make every computer economically equivalent. A brute-force algorithm that requires 10^30 operations and an algorithm that solves the same practical instances in 10^9 operations possess the same abstract computability but radically different economic capability.

This is the strongest objection to the claim that "all sufficiently intelligent systems are equivalent except for speed and cost." Speed and cost can themselves constitute capability under finite resources. A system that can discover a drug candidate within one month can do something economically meaningful that another system requiring 10,000 years cannot. An AI that reaches the correct theorem proof with 99.99% reliability can enable autonomous deployment where a 90% system cannot, even if both sometimes produce the same answer.

Reliability is particularly important because economic tasks often have nonlinear thresholds. Consider a 20-step autonomous process in which each step must be correct. If independent step reliability is *r*, total success is approximately:

```
P_success = r^20
```

At `r = 0.95`:

```
0.95^20 ≈ 35.8%
```

At `r = 0.995`:

```
0.995^20 ≈ 90.5%
```

A seemingly small raw reliability gap can therefore create a categorical difference in whether a workflow is deployable. This is one reason "faster or cheaper" is not the only possible dimension of commercial differentiation.

The second objection concerns sample efficiency and learning efficiency. Suppose two systems begin with incomplete knowledge. If one can infer a robust model of a new domain from 100 experiments and another requires 100,000, the first possesses a capability advantage that cannot be dismissed as mere inference speed. Economically, however, learning efficiency can still be represented as a resource advantage: it consumes less scarce evidence, experimental time and physical intervention per unit of acquired knowledge.

That suggests a more precise formulation of the author's hypothesis:

> Many apparent dimensions of intelligence may ultimately be interpretable as efficiency in transforming scarce inputs—compute, data, experiments, time and energy—into reliable goal achievement.

This proposition is plausible but not proven. It risks becoming tautological if "efficiency" is defined broadly enough to include every desirable cognitive property. Generalization quality, inductive bias, robustness to distribution shift and the ability to formulate useful abstractions may be called efficiencies after the fact, but doing so does not explain why one learning system possesses them and another does not.

Current scaling evidence does not support a universal convergence theorem. Hoffmann et al.'s Chinchilla work showed predictable relationships among compute, model size and data in a defined family and training regime, while later work has extended scaling behavior into downstream tasks and overtraining. Yet more recent research on relative scaling shows that gaps across distributions can converge, diverge or behave non-monotonically depending on domain and population.

Similarly, apparent "emergent abilities" do not conclusively demonstrate qualitative discontinuities. Schaeffer, Miranda and Koyejo showed that some reported emergence can be an artifact of discontinuous evaluation metrics and that underlying performance may change smoothly with scale. But this result does not prove that all meaningful capability gains are smooth or that no architectural innovation could create a qualitative advantage.

The monopoly question can now be framed more rigorously.

A sustained monopoly over raw intelligence would require some combination of:

```
persistent capability gap × low imitability
    × high customer dependence × barriers to resource acquisition
```

If model A is 5% better but model B crosses every customer acceptance threshold, A may have little monopoly rent. If A is the only model capable of performing high-value autonomous research reliably, it may possess enormous rent even if B is only temporarily behind.

Current evidence suggests that frontier gaps can move rapidly. Stanford reported that the gap between top open and closed models narrowed sharply through 2024 before reopening in 2025–2026; Epoch's four-month estimated lag also implies persistent but not obviously permanent frontier separation. Algorithmic progress has historically reduced compute requirements substantially over time. This pattern is consistent with moving-frontier competition: leaders repeatedly create temporary scarcity while followers commoditize older capability.

This resembles semiconductors more than a static natural monopoly. The leading process node can earn rents while older nodes commoditize. The frontier moves, but the identity and durability of the frontier owner remain empirical questions.

## Recursive self-improvement and the physical-frontier hypothesis

The author's strongest hypothesis is:

> Recursive self-improvement does not create infinite monopoly intelligence; it merely allows the first system to reach physical or informational constraints faster.

This is a coherent competing hypothesis, but it depends on several assumptions that must be separated.

A simple research-production model is:

```
K̇ = A(K, C, D, E) · R − δ
```

where *K* is AI-relevant knowledge, *R* is research effort, *C* is compute, *D* is usable data/experimental information, *E* is physical experimental capacity, and *A* is the productivity of research.

RSI introduces feedback because better AI raises *A* and may effectively increase *R*:

```
A_{t+1} = g(A_t, K_t)
```

Runaway growth requires the positive feedback from improved research productivity to dominate diminishing returns, bottlenecks and increasing discovery difficulty. A recent economic treatment by Jones and coauthors explicitly models this tension between AI-augmented research inputs and ideas becoming harder to find; their simulations imply substantial potential acceleration but do not imply mathematically unbounded capability or permanent monopoly.

There are at least four plausible regimes.

| Regime | Self-improvement returns | Resource frontier | Competitive implication |
|---|---|---|---|
| Diminishing | Each cycle yields less | Fixed/tight | Leader reaches plateau first; followers can converge |
| Expanding frontier | AI also improves hardware/resources | Moving outward | Lead may persist if expansion is endogenous |
| Runaway software feedback | Improvement productivity rises faster than difficulty | Loose near-term limits | Large and possibly durable capability separation |
| Bottleneck migration | AI removes one constraint, another appears | Sequential limits | Rents migrate across complements |

The first is closest to the author's physical-frontier hypothesis. It becomes more plausible if algorithmic opportunities are eventually exhausted and the remaining bottlenecks are energy, fabrication, communication latency, experimental throughput or irreducible information acquisition.

Physical limits are real. Landauer's principle places a lower bound on energy dissipation for logically irreversible computation in its relevant regime, while broader reviews identify limits arising from energy, space, manufacturing, algorithms and verification. Modern systems operate enormously above ultimate thermodynamic limits, so their existence does not imply that current AI is close to a final physical ceiling; they simply rule out literally unconstrained computation.

Complexity theory likewise constrains what intelligence can guarantee. Some problems are undecidable, and many classes of problems appear computationally hard. But complexity-theoretic hardness is not a simple ceiling on economically useful intelligence: real-world instances may have exploitable structure, approximation may suffice, heuristics can improve dramatically, and a smarter system may formulate a different problem altogether. Therefore "P versus NP" is not an argument that AI capability will soon saturate.

The strongest counterargument to convergence is endogenous resource expansion. A sufficiently capable AI need not treat today's compute, energy and experimental infrastructure as fixed. It could design chips, improve algorithms, automate factories, accelerate materials research, improve cooling, reorganize supply chains and allocate capital. In that regime, reaching the current physical constraint merely exposes the next engineering constraint. The leader's intelligence advantage can help it expand the frontier it is approaching.

This creates a feedback loop:

```
Better AI
   ↓
Faster AI research
   ↓
Better algorithms / chips / infrastructure
   ↓
More effective compute and experiments
   ↓
Better AI
```

A follower does not automatically receive those gains if the leader keeps them secret and controls the resulting infrastructure.

The strongest argument for convergence is knowledge diffusion plus parallel rediscovery. Scientific truths and algorithms are non-rival in the economic sense: once an idea becomes public, one actor's use does not prevent another's. Competitors can independently discover similar techniques, hire personnel, observe product behavior, reverse-engineer interfaces and use increasingly capable AI to reproduce research. Historically, algorithmic progress in language modeling has spread across organizations rapidly enough that no single architecture family has retained an obvious permanent lead.

The monopoly outcome therefore depends less on whether there is an abstract intelligence ceiling than on the ratio of frontier advance to diffusion:

```
M  ∝  (rate at which leader moves frontier)
      / (rate at which rivals reproduce or bypass improvements)
```

If the denominator approaches the numerator, capability commoditizes despite rapid absolute progress. If the numerator compounds and diffusion is constrained, a leader can maintain separation indefinitely even without infinite intelligence.

A temporary AI lead can also become durable through path dependence. A first mover could use superior AI to secure scarce accelerators, long-term electricity, foundry capacity, data rights, distribution agreements, customer workflows, research talent, regulatory approvals or capital. Those assets can outlive the original capability gap. This is analogous to an ISA vendor converting an early technological win into an installed software ecosystem.

Thus a useful distinction is:

**Monopoly of intelligence:** rivals cannot reproduce the underlying cognitive capability.

**Monopoly enabled by intelligence:** an early capability lead is converted into exclusive control of complementary scarce assets.

The second is much easier to justify economically and historically.

## Does AI commoditize its own moat?

AI has an unusual self-eroding property: the product being sold can help customers and competitors reproduce parts of the engineering effort that generated the product.

A powerful coding model can help teams build inference engines. A research model can assist with architecture experiments. An AI capable of chip design can help create alternative accelerators. A model that automates migration can make customers less dependent on the model's own surrounding platform.

This does not mean every AI provider necessarily destroys its own moat. Providers can limit access to frontier capabilities, keep training methods proprietary, charge for APIs rather than weights, integrate vertically with cloud infrastructure, or embed their models into persistent workflow state. The economic contest is therefore between two rates:

```
Moat creation rate    vs.    Moat reproduction rate enabled by AI
```

If AI makes imitation cheaper faster than leaders can create new differentiation, intelligence behaves increasingly like a commodity. If leaders repeatedly produce new capabilities whose replication lag remains economically significant, frontier intelligence can remain a high-margin product even while older intelligence commoditizes.

The current evidence favors neither extreme conclusively. Aggregate model gaps have both narrowed and widened over short periods; task-level capability remains jagged; test-time search can allow a weaker base model to exceed a stronger model on particular reasoning benchmarks; and algorithmic efficiency continues to improve.

The most defensible hypothesis is therefore layered commoditization:

1. A new capability appears at one or a few frontier labs.
2. It earns scarcity rents.
3. The technique diffuses, scales down or is approximated.
4. Multiple models cross commercial acceptance thresholds.
5. Pricing power migrates to the next scarce layer: compute, proprietary data, distribution, physical experimentation, trusted deployment or the next frontier capability.

That pattern is much closer to semiconductor history than to a permanent monopoly over an indivisible thing called intelligence.

## Management framework and falsifiable indicators

Senior management should treat AI portability as a strategic balance-sheet capability analogous to manufacturing redundancy, source-code escrow, disaster recovery or qualified semiconductor alternatives.

The objective should not be maximal multi-vendor complexity. Maintaining alternatives has real cost. The objective is to maintain enough substitutability that no supplier can appropriate an unacceptable fraction of the value created by the enterprise's own workflows.

A rigorous framework begins with dependency mapping. For every strategically important AI workflow, identify which assets are provider-specific: prompts, fine-tuning, memory, embeddings, tool schemas, agent logic, safety policies, data connectors, proprietary runtimes and model-specific evaluations.

Next establish enterprise-owned acceptance tests. NIST's emphasis on repeatable TEVV and context-specific validity provides the right conceptual model: a substitute should be accepted because it meets the enterprise's requirements, not because it has a higher public leaderboard score.

Then measure a quantity analogous to recovery time objective:

```
TTS = time to substitute
```

For a production AI workload, TTS is the elapsed time required to move from the incumbent to an independent model/inference stack while meeting the acceptance envelope.

Also measure:

```
CTS = cost to substitute
```

and

```
QSR = qualified substitute ratio
    = (critical workloads with ≥2 qualified independent alternatives)
      / (critical AI workloads)
```

These are more strategically useful than counting AI vendors.

A mature procurement policy could classify workloads as follows:

| Workload class | Supplier structure | Recommended posture |
|---|---|---|
| Frontier-exclusive | Only one model meets threshold | Accept temporary dependence; cap exposure and preserve data portability |
| Frontier-contestable | Two or more frontier models qualify | Maintain live A/B qualification |
| Commodity intelligence | Many models qualify | Route dynamically on cost/reliability |
| Stable specialized | Narrow repeated task | Consider fine-tuned or self-hosted open-weight model |
| Safety-critical | Qualification dominates raw capability | Prioritize version stability, independent verification and controlled deployment |

The enterprise should also distinguish model second sourcing from training sovereignty. Most companies do not need to train a frontier foundation model. But companies with existential dependence on AI may rationally maintain enough internal capability to fine-tune, distill, evaluate and operate open-weight alternatives. The purpose is not necessarily to beat frontier labs; it is to preserve bargaining options.

A quantitative procurement model can make the tradeoff explicit. Let:

- *V* = annual business value created by the AI-enabled workload;
- *F_I* = incumbent supplier fees;
- *F_C* = fees under competitive sourcing;
- *M* = annual portability-maintenance cost;
- *E* = expected annual disruption loss avoided through redundancy.

Then second sourcing is economically justified when:

```
(F_I − F_C) + E  >  M
```

For example, suppose an AI workflow creates $200 million in annual enterprise contribution, the incumbent can capture $30 million in annual fees under dependence, competitive alternatives would reduce this to $20 million, maintaining independent evaluations and an alternative stack costs $4 million annually, and expected resilience benefits are $2 million. The portability program creates an expected:

```
(30 − 20) + 2 − 4 = $8 million
```

of annual value even if the second model rarely handles production traffic. These numbers are illustrative rather than empirical estimates.

The central theory in this report produces several falsifiable indicators.

### Evidence favoring durable intelligence monopoly

- The capability gap between the leading model and the best independent substitute widens persistently across new, contamination-resistant, economically relevant tasks, rather than only on aggregate legacy benchmarks.
- Replication lag grows with each model generation despite competitors receiving comparable compute and time.
- AI-assisted R&D disproportionately increases the leader's research productivity, producing a self-sustaining acceleration rivals cannot match.
- Frontier capability depends increasingly on proprietary data, experimental systems or training methods that competitors cannot recreate.
- Customers repeatedly fail to qualify second models even after substantial AI-assisted migration and evaluation investment.
- Open-weight and independent models cease approaching previous frontier capability on a roughly bounded time lag.

### Evidence favoring intelligence commoditization

- The time lag between frontier capability and broadly available substitutes continues to shrink or remains bounded while absolute capability rises.
- Different model families converge on task-specific acceptance thresholds even when their architectures and training pipelines differ.
- Smaller or cheaper models repeatedly match older frontier performance through algorithmic improvements; existing research on capability density and algorithmic progress is suggestive but not sufficient by itself.
- AI-assisted software and workflow migration reduces measured TTS and CTS by orders of magnitude.
- Enterprise evaluations show that model substitution becomes routine without material redesign.
- Price differences among model suppliers increasingly track compute, latency, reliability and service-level guarantees rather than unique cognitive ability.

### Evidence favoring the author's RSI-as-fast-convergence hypothesis

- Successive self-improvement cycles show decreasing marginal capability gains per unit of AI-R&D effort.
- Multiple labs independently approach similar performance ceilings despite different research approaches.
- Bottlenecks increasingly move from algorithms into power, fabrication, communication, experiments and data acquisition.
- Research automation speeds all major labs roughly proportionally, reducing rather than widening capability dispersion.
- The economic value of additional "intelligence" increasingly manifests as lower compute requirements rather than previously impossible task classes.

### Evidence against that hypothesis

- AI research productivity accelerates superlinearly with capability for a sustained period.
- Better AI systematically discovers methods that expand effective compute or data faster than physical bottlenecks tighten.
- Capability differences generate compounding advantages in acquiring compute, capital, experiments and talent.
- A leading system unlocks economically important task classes that remain inaccessible to followers for progressively longer intervals.
- New algorithmic insights repeatedly shift rather than approach any apparent saturation frontier.

The monitoring strategy should therefore focus on replication lag, substitution cost and acceptance-threshold breadth, not on a single leaderboard.

The deepest strategic conclusion from the semiconductor analogy is that second sourcing has never fundamentally been about having "two vendors." It is about controlling the buyer's outside option.

In the 1970s, the outside option was often a second fab producing an interchangeable chip.

With x86, Arm and RISC-V, the outside option moved upward toward architectural compatibility and implementation rights.

With AI-assisted engineering, an outside option can increasingly be manufactured by the buyer itself through automated porting, redesign and verification.

And with AI itself, the decisive outside option will be the enterprise's ability to move its organizational cognition—its data, memory, tools, workflows and acceptance criteria—from one model to another.

The central question, *can intelligence itself sustain a monopoly?*, therefore admits a conditional rather than categorical answer.

Yes, temporarily and perhaps for long periods, if a particular system possesses economically decisive capabilities that substitutes cannot reproduce within the relevant time horizon. Raw capability differences in reliability, generalization, learning efficiency and reasoning can matter enormously even if all systems are computationally universal in the abstract.

No permanent monopoly follows merely from being first to advanced intelligence or even from recursive self-improvement. RSI can create acceleration, but whether that acceleration produces durable divergence depends on returns to research, diffusion, complementary resources and the capacity to expand physical frontiers. There is no established universal scalar intelligence ceiling, but neither is there evidence that intelligence improvement can evade finite computation, information and physical constraints indefinitely.

The more robust prediction is that pricing power will migrate toward whatever remains difficult to substitute.

If software porting becomes cheap, ISA lock-in weakens.

If models become interchangeable, model margins weaken.

If training algorithms diffuse, scarce compute and energy become more important.

If compute commoditizes, exclusive data, experimental capability, trusted distribution or regulated access may become the bottleneck.

If AI automates the reproduction of those capabilities too, the bottleneck moves again.

The strategic objective for the enterprise is consequently not to predict the final bottleneck. It is to build an organization that can follow it.

The enduring procurement principle from semiconductor history can be restated for the AI era:

**Do not measure independence by the number of suppliers you can buy from. Measure it by how cheaply and quickly you can make the incumbent unnecessary.**

## Bibliography

### Semiconductor history and industrial economics

Benjamin Klein, Robert G. Crawford and Armen A. Alchian, "Vertical Integration, Appropriable Rents, and the Competitive Contracting Process," *Journal of Law and Economics* 21(2), 1978, establishes the appropriable-quasi-rent and post-contractual opportunism framework used here.

Joseph Farrell and Nancy Gallini, "Second-Sourcing as a Commitment: Monopoly Incentives to Attract Competition," develops the adoption-commitment model in which a monopolist can benefit from committing to post-adoption competition.

Andrew R. Dick, "An Efficiency Explanation for Why Firms Second Source," *Economic Inquiry* 30, 1992, analyzes production pooling and demand uncertainty and tests implications against semiconductor evidence.

Paul Klemperer, "The Competitiveness of Markets with Switching Costs," *RAND Journal of Economics* 18(1), 1987, develops the dynamic pricing implications of customer lock-in.

Farrell and Klemperer, "Coordination and Lock-In: Competition with Switching Costs and Network Effects," *Handbook of Industrial Organization*, 2007, provides a broad synthesis of switching costs, network effects and ex post market power.

### Intel, AMD and IBM

*Advanced Micro Devices, Inc. v. Intel Corp.*, California Supreme Court, 1994, provides a primary judicial account of the 1982 technology-exchange agreement, Intel's desire for an 8086 second source and the later 80386 sole-source dispute.

The Computer History Museum's Intel 386 business-strategy oral history records Intel executives' recollections of the second-source environment and Intel–AMD relationship.

Dave House's Computer History Museum oral history specifically recounts IBM's emphasis on multisourcing and Intel's later ability to avoid it on the 386.

### ISA governance

Arm's current investor filing describes Technology License Agreements, Architecture License Agreements, licensing fees and royalty revenue.

Arm's architecture documentation describes the ISA as the hardware–software contract underlying compatible execution.

RISC-V International's FAQ and governance materials document the open, royalty-free ISA and the distinction between an open standard and open-source implementations.

AMD's 2009 SEC filing documents the Intel–AMD patent cross-license.

Official vendor documentation describes Infineon TriCore, Cadence Xtensa and Synopsys ARC proprietary processor architectures.

### Portability and synthetic second sourcing

NVIDIA's CUDA documentation defines CUDA as a platform encompassing programming models, runtimes, libraries, compilers and tools.

Davis et al., "Taking GPU Programming Models to Task for Performance Portability," compares CUDA, HIP, Kokkos, RAJA, OpenMP, OpenACC and SYCL across heterogeneous GPU systems.

Cheng et al., "CODEMENV: Benchmarking Large Language Models on Code Migration," ACL Findings 2025, provides direct empirical evidence on contemporary LLM migration performance.

Zhang et al., "Introducing Compiler Semantics into Large Language Models as Programming Language Translators," EMNLP Findings 2024, evaluates C-to-x86 translation with behavioral testing.

CodeRosetta, NeurIPS 2024, studies model-based translation involving C++, CUDA and parallel programming.

### AI openness and portability

The Open Source Initiative's Open Source AI Definition 1.0 provides a formal distinction between open-source AI and mere weight availability.

The Model Context Protocol specification provides an example of standardizing the tool/context interface around language models.

NIST's AI Risk Management Framework, Generative AI Profile and ARIA materials provide the evaluation, verification and validation framework used in the enterprise strategy discussion.

### LLM scaling, convergence and evaluation

Hoffmann et al., "An Empirical Analysis of Compute-Optimal Large Language Model Training," NeurIPS 2022, provides the Chinchilla scaling results.

Gadre et al., "Language Models Scale Reliably with Over-Training and on Downstream Tasks," ICLR 2025, extends scaling analysis beyond conventional training regimes.

"Relative Scaling Laws for LLMs" reports empirical cases of convergence, divergence and mixed behavior across distributions as models scale.

Schaeffer, Miranda and Koyejo, "Are Emergent Abilities of Large Language Models a Mirage?" demonstrates the sensitivity of apparent emergence to evaluation metrics.

Stanford HAI's 2026 AI Index reports current evidence on closed/open model gaps and benchmark limitations, while Epoch AI tracks capability and accessibility gaps.

### Algorithmic progress, inference-time search and RSI

Ho et al., "Algorithmic Progress in Language Models," estimates the historical rate at which algorithms reduced compute requirements for a given language-model performance threshold.

Zhao, Awasthi and Gollapudi, "Sample, Scrutinize and Scale," ICML 2025, documents substantial capability gains from inference-time search and verification.

Jones, Hermle, Jones, Korinek, Tonetti and McCrory, "Recursive Self-Improvement and the Pace of AI Progress," 2026, models the interaction of AI-accelerated research with increasing idea difficulty.

Bormashenko's review of the Landauer bound and Markov's review of fundamental computation limits provide the physical-computation context; neither should be interpreted as evidence that present AI systems are close to those ultimate limits.

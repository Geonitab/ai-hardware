# Law, regulation and reporting in Europe {#law-regulation-and-reporting-in-europe}

European law reaches AI hardware at a few identifiable points, and at each it measures something other than the work the hardware does. The chapter concerns **L4 Facility** and **L5 Energy**, where most instruments sit, and the **token ledger** (Chapter 2 defines it), the unit that none of the instruments examined here measures. It bears on the **binding constraint**, because permitting and grid connection are part of the time a facility takes, whereas reporting duties follow operation. It examines **T3**, that buildings are slower than chips, only as far as the legal calendar bears on it, and **T4**, that heat is an asset only where there is a sink, by reading what the duty on waste heat requires. It touches **T5** where Implementing Regulation (EU) 2024/2690, under NIS 2, makes supplier diversification a documented criterion. Instrument texts, guidance, and Commission reports are **E2**; lower grades are marked. The law is stated as of 2026-12-04; nothing here is legal advice.

*Research question: Where does European law reach AI hardware, whom does it address and what does it measure, and does the calendar of permitting and reporting move at the pace of the chips or of the buildings?*

*Answer in brief: In the instruments read, the law reaches the model through a count of training operations, the facility through energy, water, and heat, and the product through ecodesign, security, and waste rules; each has a different addressee and the chip as such is almost never named. No instrument read measures a token. The duty to reuse waste heat is conditional; the Swedish Government and the Commission read it differently and the text read does not settle which reading the Directive supports. T3 is open: the five institutional duties checked were each late or are pending (no rate is drawn), which is a finding about the law and not about buildings, and no measured permitting or connection time was read. T4 is open, and so is T5 (supplier diversification is a criterion to document, not a duty). The counter-position on reporting burdens is answered on reach only.*

![A map from instrument to addressee to hardware layer, L1 Silicon to L5 Energy](images/diagram_22_obligation_map.png)

*Figure 22.1: The obligation map of this chapter, from instrument through addressee (provider, operator, manufacturer) to the hardware layers L1 to L5 that each instrument reaches.*

## Reading the instruments

The chapter argues eight numbered propositions, each the book's own claim; a sentence that goes beyond its source says "the book's reading". Every legal sentence names the instrument and its status: in force, adopted but not in force, or proposal. Statements about the future carry the labels of *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)): *observable*, *expected*, or *speculation* (a prospect for which the evidence read gives no support). A decided instrument with a date, or an institution's stated plan, is *expected* and attributed; a target for which no co-legislator has yet taken a position is *speculation*, with the reason given. *AI Environment*, Chapters 18, 21 and 22 ([14, Nordqvist, 2026](29_references.md#source-14)), covers the footprint of AI and *AI Export Control* ([15, Nordqvist, 2026](29_references.md#source-15)) export control. National law is Swedish unless stated.

## Proposition 1: law reaches the model, the facility, and the product

**Proposition 1.** In the instruments read here, and leaving export control to *AI Export Control*, law reaches AI hardware at three points, the model, the facility, and the product, and almost never the chip as such. Each has a different addressee.

| Point | Instruments | Addressee | Layers reached | What it asks |
|---|---|---|---|---|
| Model | Regulation (EU) 2024/1689, Arts 51 to 55, Annex XI, consolidated 27 July 2026 ([2201, European Union, 2024](29_references.md#source-2201)) | Provider of a general-purpose AI model | L1 to L3 as a count of operations; L4 only in Art 55(1)(d) | Compute presumption, documentation of compute and energy, and protection of physical infrastructure for systemic-risk models |
| Facility, reporting | Directive (EU) 2023/1791 Arts 12, 26, 33 ([2225, European Union, 2023](29_references.md#source-2225)); Delegated Regulation (EU) 2024/1364 ([2226, European Commission, 2024](29_references.md#source-2226)) | Owner or operator of a data centre | L4, L5 | Public information, indicators, heat reuse unless infeasible, and a rating |
| Facility, security | NIS 2, Directive (EU) 2022/2555, Arts 21, 23 ([2275, European Union, 2022](29_references.md#source-2275)) | Data centre or cloud computing service provider | L4 | Risk-management measures, incident reporting |
| Product | Regulation (EU) 2019/424 ([2259, European Commission, 2019](29_references.md#source-2259)); Cyber Resilience Act, Regulation (EU) 2024/2847 ([2280, European Union, 2024](29_references.md#source-2280)); WEEE Directive 2012/19/EU ([2262, European Union, 2012](29_references.md#source-2262)) | Manufacturer, producer | L1 to L3 as a purchased product | Efficiency, firmware support, security by design, and end-of-life treatment |

The provider of a general-purpose AI model, under Article 3(3) of the AI Act, develops a model or has one developed and places it on the market under its own name; an operator that only hosts compute is not a provider by that fact (the book's reading).

The support for "almost never the chip" is a set of absences and exceptions. The AI Act counts floating-point operations and names no accelerator; its only reach into buildings is Article 55(1)(d), which requires providers of models with systemic risk to protect the model and "the physical infrastructure of the model", a phrase it does not define. The ecodesign Regulation defines an auxiliary processing accelerator, such as a GPU, only as part of a server. The Cyber Resilience Act names chips only by function, as microprocessors, ASICs, and FPGAs with security-related functionalities (Annex III). In a hypothetical colocation estate, three legal persons stand behind one rack: the operator reports energy, the model provider owes documentation, and the manufacturer owes firmware support.

## Proposition 2: the compute threshold counts operations, not tokens

**Proposition 2.** The compute threshold of Article 51(2) turns a hardware quantity into a legal presumption. It counts cumulative training operations, not tokens, precision, or utilisation. That makes it a quantity a provider can estimate before training (at least in part), and a poor measure of what a model does once deployed; the Act holds other routes to the same status.

### What Articles 51 to 55 say

A general-purpose AI model has systemic risk if it has high-impact capabilities, evaluated with appropriate tools and benchmarks, or by Commission decision on the criteria of Annex XIII (Article 51(1)). Article 51(2) presumes high-impact capabilities when "the cumulative amount of computation used for its training measured in floating point operations is greater than 10^25". Article 3(67) defines a floating-point operation without fixing a precision ([2201, European Union, 2024](29_references.md#source-2201)). The presumption is rebuttable (Article 52(2)). A provider must notify the Commission within two weeks after the threshold is met or it becomes known that it will be met (Article 52(1)); the Commission's guidance (not binding law) reads this to require notification before training ends where the threshold is reasonably likely to be reached ([2203, European Commission, 2025](29_references.md#source-2203)).

Article 51(3) lets the Commission amend the thresholds by delegated act "in light of evolving technological developments, such as algorithmic improvements or increased hardware efficiency", so that they reflect the state of the art; hardware efficiency is a named reason to move the number. The power runs until at least 1 August 2029 ([2202, European Union, 2026](29_references.md#source-2202)). No delegated act under Article 51(3), or under Article 53(5) on measuring compute and energy, was found as of 2026-12-04 (*none found*, a negative from searches). The AI omnibus, Regulation (EU) 2026/1744, did not amend Articles 51 to 55 or Annexes XI to XIII, as far as a comparison with the consolidated text shows.

Every provider of a general-purpose AI model must keep Annex XI technical documentation for the AI Office and national authorities on request (Article 53(1)(a)), including the computational resources used for training and the "known or estimated energy consumption of the model", estimated from computational resources where unknown (Section 1, point 2(d) and (e)). Fines of up to 3 % of annual worldwide turnover or EUR 15 million, whichever is higher (Article 101), apply from 2 August 2026, and models placed on the market before 2 August 2025 must comply by 2 August 2027 (Article 111(3)). The voluntary Code of Practice lists physical access restrictions and confidential computing among its security measures ([2204, European Commission, 2025](29_references.md#source-2204)).

### What the threshold counts, and what it does not

The Commission's guidelines of 19 November 2025 set an indicative criterion below the systemic-risk line: a model that can generate language, text-to-image, or text-to-video and was trained with more than 10^23 FLOP is considered a general-purpose AI model, roughly a one-billion-parameter model. The Commission calls training compute "an imperfect proxy for generality and capabilities" while choosing a threshold for that criterion as the most suitable approach at present; the sentence concerns the 10^23 criterion, not the 10^25 presumption. A party that modifies a model becomes a provider, by the indicative criterion, above one third of the original training compute or, where the modifier cannot know or estimate it, above one third of 10^23 FLOP (one third of 10^25 FLOP if the original has systemic risk) ([2203, European Commission, 2025](29_references.md#source-2203)).

The guidelines count compute that directly contributes to parameter updates and forward passes that generate non-public synthetic data; evaluation and red-teaming need not be counted. All operations count equally "independently of floating-point precision", and providers may use any method accurate within 30 % in their best judgement, in particular C = N · L · H · U (units, time in seconds, peak FLOP/s, utilisation). The threshold covers training only: compute spent serving tokens does not enter it.

Hooker, in a preprint essay (E5) written before the 2025 guidelines, argues against fixing a number: the relation between compute and risk is uncertain and changing, no clear justification exists for the thresholds chosen, and training FLOP ignores compute spent after training ([2206, Hooker, 2024](29_references.md#source-2206)). Sastry and co-authors, also in a preprint (E5), call compute "detectable, excludable, and quantifiable" ([2298, Sastry et al., 2024](29_references.md#source-2298)). The book's reading is that the Act answers part of Hooker's objection: Article 51(1)(a) reaches a model by capabilities whatever its compute, Article 51(1)(b) by Commission decision, Article 52(2) lets a provider rebut the presumption, and Article 51(3) lets the Commission move the number. None of these measures what a deployed model does per token.

### Worked arithmetic: 10^25 FLOP in H100-hours

The arithmetic is the book's own (E5), on the Commission's formula and example inputs. H = 989 × 10^12 FLOP/s is the dense BF16 peak of one H100 SXM GPU (per GPU, not per node), and U = 0.5. NVIDIA's product page lists 1,979 teraFLOPS for BF16 "with sparsity", so the dense value is half of that, 989, which the Commission's example uses; the page does not print the dense value, and the halving is the book's. The page lists 3,958 teraFLOPS for FP8 with sparsity, and the book takes half, 1,979, as the dense FP8 peak (an assumption, since the page prints only the sparse figure) ([2296, NVIDIA, 2026](29_references.md#source-2296)). The formula inherits whichever peak and precision the provider declares.

| Step | Calculation | Result |
|---|---|---|
| FLOP per H100-hour, dense BF16 | 3,600 s × 989 × 10^12 FLOP/s × 0.5 | 1.78 × 10^18 FLOP |
| H100-hours to reach 10^25 FLOP | 10^25 ÷ 1.78 × 10^18 | 5.6 × 10^6 H100-hours |
| Same at U = 0.3 | 10^25 ÷ (3,600 × 989 × 10^12 × 0.3) | 9.4 × 10^6 H100-hours |
| Same at the dense FP8 peak, U = 0.5 | 10^25 ÷ (3,600 × 1,979 × 10^12 × 0.5) | 2.8 × 10^6 H100-hours |
| Wall-clock on 10,000 H100, dense BF16 | 5.6 × 10^6 ÷ 10,000 | 560 hours, about 23 days |
| Accelerators for 90 days, dense BF16 | 5.6 × 10^6 ÷ (90 × 24) | about 2,600 H100 |
| Commission's example, 370,000 H100-hours | 3.7 × 10^5 × 3,600 × 989 × 10^12 × 0.5 | 6.6 × 10^23 FLOP |
| Modification criterion, original unknown | (10^23 ÷ 3) ÷ 1.78 × 10^18 | about 1.9 × 10^4 H100-hours |

The Commission's example run is about 15 times below 10^25 (10^1.18). The law counts all operations equally whatever the precision, so the same 10^25 FLOP needs about half the H100-hours at the dense FP8 peak as at the dense BF16 peak (U held at 0.5). The 30 % margin governs the method and not the inputs: moving U from 0.5 to 0.3 changes the answer by 67 %, so two providers can declare compliant figures for the same run that differ by more than 30 %.

## Proposition 3: reporting measures the building, not the work

**Proposition 3.** The reporting regime measures energy, water, and heat of the building and not the work done in it. No instrument read for this chapter measures per token, per FLOP, or per inference, so any disclosure of the token ledger is voluntary.

### The facility

Article 12(1) of the Directive requires Member States to have owners and operators of data centres with an installed IT power demand of at least 500 kW make the Annex VII information public each year from 15 May 2024, excluding trade secrets; the Commission's database is public only in aggregate (Article 12(3)), and Article 12(4) encourages operators of 1 MW or more to apply the most recent version of the EU Code of Conduct, whose current Best Practice Guidelines are the 2025 edition ([2225, European Union, 2023](29_references.md#source-2225)) ([2238, Acton et al., 2025](29_references.md#source-2238)).

Delegated Regulation 2024/1364 sets reporting by 15 September 2024 and by 15 May each year from 2025. Its four indicators, PUE, WUE, ERF, and REF, are ratios whose denominators are energy, never a unit of computation (Chapter 19 develops them). What only the Regulation supplies is where it measures: E_IT at every uninterruptible power system (UPS) connected to IT equipment, summed over them, and not at one UPS output (the EN 50600-4-2 category 1 point), E_DC at the input before the supply transfer switchgear, and as reused only energy leaving the data-centre boundary. ICT capacity is the sum of server SERT active-state performance "or equivalent", storage in raw petabytes, and data traffic; how SERT treats GPU servers was not established ([2226, European Commission, 2024](29_references.md#source-2226)). The Commission calls the traffic indicators "not directly relevant"; the 2026 rating act, adopted and not in force, would remove them ([2228, European Commission, 2026](29_references.md#source-2228)) ([2229, European Commission, 2026](29_references.md#source-2229)). That no indicator is per token, per FLOP, or per inference comes from reading the Annexes, not a full-text search.

In the 2024 reporting period 770 data centres reported, about 36 % of the estimated reportable total, with six Member States reporting none; the Commission rated 70.1 % of the data reliable, which the book reads as internally consistent and not independently verified. The weighted PUE was 1.36, WUE 0.58 m³/MWh and REF 0.86, for operation in 2023 (the report says "in 2024"; the operation year is the book's inference from Article 3(1) of Delegated Regulation 2024/1364, "the calendar year immediately preceding the reporting year"). Colocation operators often cannot obtain IT-side indicators ([2228, European Commission, 2026](29_references.md#source-2228)). An NGO analysis found the same participation and no known consequence for non-reporting ([2239, Adams, 2025](29_references.md#source-2239)), and trade press quoted a researcher's view that "important variables are often incomplete or inconsistent" ([2240, Dees, 2026](29_references.md#source-2240)); both are E5.

The scheme moves in three steps. On 21 September 2026 the Commission adopted (C(2026) 3472 final) a delegated regulation amending 2024/1364. The scrutiny period of Article 34(6) is two months from notification, extendable by two; if notified on 21 September the first period ended on 21 November 2026 unless extended. No objection, extension, or Official Journal publication was found as of 2026-12-04, so the act is adopted and not shown to be in force ([2229, European Commission, 2026](29_references.md#source-2229)). It creates a label with PUE classes from A (at most 1.15) to G (above 1.9), WUE classes from A (at most 0.1) to G (above 1.0), and a "waste heat reuse ready" flag ([2230, European Commission, 2026](29_references.md#source-2230)). Labels are generated from 15 August 2027 (*expected*, once the act is published); no minimum grade is required. A review by 31 December 2028 may consider "indicators to measure the performance of the ICT equipment energy use"; an IT-side indicator is *speculation*. The third step is a consultation on minimum performance standards closing on 14 December 2026, with a proposal planned for Q2 2027 (*expected*, on the Commission's plan) ([2228, European Commission, 2026](29_references.md#source-2228)) ([2232, European Commission, 2026](29_references.md#source-2232)).

### The model

The AI Act's energy item has the same shape. Annex XI asks for "known or estimated energy consumption of the model" with no boundary or method; the book's inference (E5, since the Code of Practice's documentation form could not be read in the relevant fields) is that two providers' figures cannot be compared ([2201, European Union, 2024](29_references.md#source-2201)) ([2205, European Commission, 2025](29_references.md#source-2205)). No Article 53(5) delegated act on measurement was found.

### Corporate and taxonomy reporting

Under the CSRD as amended by Omnibus I, Directive (EU) 2026/470 (in force since 18 March 2026, transposition by 19 March 2027), only undertakings above both EUR 450 million net turnover and 1,000 employees report, for financial years starting on or after 1 January 2027 ([2251, European Union, 2013](29_references.md#source-2251)) ([2252, European Union, 2026](29_references.md#source-2252)). The revised standards, Delegated Regulation (EU) 2026/1563, ask for energy in MWh (E1-7), Scope 2 emissions, location- and market-based (E1-8), and water withdrawal and discharge (E3-4): quantities of the organisation, not of output ([2255, European Commission, 2026](29_references.md#source-2255)). Prop. 2026/27:21 proposes Swedish thresholds of more than 1,000 employees and SEK 5 billion from 19 March 2027, undecided ([2256, Regeringen, 2026](29_references.md#source-2256)). Taxonomy activity 8.1 asks for the Code of Conduct's "expected practices", audited at least every three years, and nothing per unit of work ([2257, European Commission, 2021](29_references.md#source-2257)).


### The bridge: a voluntary token ledger

The facility reports E_DC and E_IT, the energy side of joules per token, but nothing in the instruments read reports the token count, and a provider documents training FLOP and an unbounded energy figure, not the tokens it later serves. An operator that wants joules per token has to join the record's energy to a count from its own serving system, as the guide below does.

## Proposition 4: the duty on waste heat is conditional, and the Swedish bill is narrower than the Commission's reading

**Proposition 4.** The duty on waste heat is conditional on feasibility. The Swedish Government and the Commission read Article 26(6) differently, the Swedish bill limits the duty to sites that have made the cost-benefit analysis, and the text read here does not settle which reading the Directive supports. The reuse data cannot show where the heat goes.

Article 26(6) requires Member States to ensure that data centres with a total rated energy input above 1 MW utilise waste heat or other recovery "unless they can show that it is not technically or economically feasible in accordance with the assessment referred to in paragraph 7". The paragraph does not say "new" or "existing": it names every data centre above the threshold, which supports the Commission's reading, but the assessment it points to is the cost-benefit analysis of Article 26(7)(d), required when such a data centre is newly planned or substantially refurbished, which is the textual footing of the Government's reading. The duty rests on Member States, so national law determines how it binds the operator. "Total rated energy input" is read by the Recommendation and the Swedish bill as a theoretical maximum, not measured use ([2227, European Commission, 2024](29_references.md#source-2227)) ([2236, Regeringen, 2026](29_references.md#source-2236)).

Transposition fell due on 11 October 2025 ([2225, European Union, 2023](29_references.md#source-2225)). The Commission reads the duty broadly: Recommendation (EU) 2024/2395 says it "applies to all operating data centres above 1 MW threshold where waste heat or other waste heat recovery applications are not currently used"; a Recommendation is not binding. The Swedish Government does not follow that reading in Prop. 2026/27:20 (of 19 November 2026, submitted on 24 November), which calls it "not fully in line with the wording" of the Directive (the book's translation). It proposes a new 4 a § in lagen (2014:268), from 1 April 2027: a data centre with installed power above 1 MW that has carried out the analysis must, if feasible, "ska utnyttja spillvärme eller vidta åtgärder för att säkerställa återvinning av spillvärme". The bill is undecided (motions open to 9 December 2026), so the date is *expected* only if it is adopted as proposed. One feature makes it narrower than the Commission's reading: the duty applies only to sites built or rebuilt, which have therefore done the analysis. The threshold in installed power rather than energy supply does not narrow it, since the bill defines installed power as the theoretical maximum at the electricity delivery boundary, the same quantity as the Commission's rated maximum ([2236, Regeringen, 2026](29_references.md#source-2236)).

Whether the bill's limit is a transposition shortfall is for the Commission and the Court of Justice; the infringement record was not checked. The current law, lagen (2014:268), has no data-centre rule ([2237, Sveriges riksdag, 2014](29_references.md#source-2237)), and no data-centre-specific waste-heat rule was found in the Swedish texts read (Miljöbalken 2 kap. was read only at the sections cited in Proposition 8).

The threshold counts the whole facility. The conversion to IT load is an indicative boundary by the book's arithmetic, because the 1 MW test is a theoretical maximum and PUE is a ratio of annual energies: at the EU weighted-average PUE of 1.36 from the first round, 1 MW is about 0.74 MW of IT load, and at an assumed PUE of 1.5 about 0.67 MW. A design should use its own peak ratio, which the annual average does not give.

For T4 the book predicts reuse concentrated where heat networks and off-takers exist and negligible elsewhere; T4 would be weakened if reuse were common without a sink, or absent where sinks exist and the duty applies. Article 26(6) is conditional, and Article 26(8)(c) lets Member States exempt sites whose heat is used in a district-heating network; this is consistent with the prediction but shows only that lawmakers made reuse conditional. The data cannot test the distribution: 67 of 770 reporting sites reported any reuse, about 1.8 % of heat, from a sample of about 36 % of the estimated total, and the Commission says the figure may not be fully representative and that known heat reuse projects exist in Member States that reported no data centres on heat reuse ([2228, European Commission, 2026](29_references.md#source-2228)). The report gives no breakdown of the 67 sites by Member State. T4 is therefore open.

## Proposition 5: five institutional duties were late, and a different clock can bind a build

**Proposition 5.** The duties that fall on institutions (the Commission and the Member States) were late or are still pending in every case checked here. Reporting duties follow operation and so do not set the time a facility takes; the pre-construction analysis, permitting, and grid connection can, and this chapter holds no measured time for any of them. T3 is therefore open.

A label is given only for dates still in the future.

| Date | Instrument and provision | Status on 2026-12-04 | Label |
|---|---|---|---|
| 15 May 2024, then yearly | EED Art 12(1), 500 kW or more ([2225, European Union, 2023](29_references.md#source-2225)) | In force, applies | none (passed) |
| 2 Aug 2025 | AI Act Chapter V; Art 101 and Commission powers from 2 Aug 2026 ([2201, European Union, 2024](29_references.md#source-2201)) | In force, applies | none (passed) |
| 11 Oct 2025 | EED Art 36(1), transposition of Art 26(6) ([2225, European Union, 2023](29_references.md#source-2225)) | Date passed; Swedish bill pending | none (passed) |
| 15 Jan 2026 | Cybersäkerhetslag (2025:1506) ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)) | In force | none (passed) |
| 11 Sep 2026 | CRA Art 14 reporting ([2280, European Union, 2024](29_references.md#source-2280)) | In force, applies | none (passed) |
| 21 Sep 2026 | Rating act C(2026) 3472 ([2229, European Commission, 2026](29_references.md#source-2229)) | Adopted; scrutiny (two months from notification, extendable); no publication found | none (passed) |
| 31 Dec 2026 | ESPR Art 79(1), ecodesign provisions for servers continue until this date ([2260, European Union, 2024](29_references.md#source-2260)) | In force | *Expected* (dated provision) |
| 1 Jan 2027 | Digitaliseringsmyndigheten becomes the Swedish authority for digital infrastructure ([2277, Sveriges regering, 2025](29_references.md#source-2277)) | Dated provision of an ordinance in force | *Expected* (dated provision) |
| 19 Mar 2027 | Omnibus I transposition ([2252, European Union, 2026](29_references.md#source-2252)); Swedish date proposed in Prop. 2026/27:21 | Directive in force; Swedish bill before the Riksdag, undecided | *Expected* (Directive); Swedish date *expected* if adopted |
| 1 Apr 2027 | Swedish 4 a § in lagen (2014:268) ([2236, Regeringen, 2026](29_references.md#source-2236)) | Bill before the Riksdag, undecided | *Expected* if adopted as proposed |
| Q2 2027 | Commission proposal on minimum performance standards ([2228, European Commission, 2026](29_references.md#source-2228)) | Plan | *Expected* (Commission's plan) |
| 2 Aug 2027 | AI Act Art 111(3), models placed before 2 Aug 2025 ([2201, European Union, 2024](29_references.md#source-2201)) | In force | *Expected* (dated provision) |
| 15 Aug 2027 | First labels under the rating act ([2229, European Commission, 2026](29_references.md#source-2229)) | Not shown to be in force | *Expected* once the act is published |
| Q4 2027 | Adoption target, Cloud and AI Development Act, COM(2026) 502 ([2283, General Secretariat of the Council of the European Union, 2026](29_references.md#source-2283)) | Proposal | Adoption in Q4 2027 *speculation* (no position on the text by either co-legislator) |
| 2 Dec 2027; 2 Aug 2028 | AI Act high-risk systems, Annex III and Annex I, as amended by the omnibus ([2202, European Union, 2026](29_references.md#source-2202)) | In force | *Expected* (dated provision) |
| 11 Dec 2027 | CRA main obligations ([2280, European Union, 2024](29_references.md#source-2280)) | In force | *Expected* (dated provision) |

An act in force binds, an act adopted and in scrutiny binds once scrutiny has ended without objection and it is published, and a bill, a proposal, and a plan do not. The Cloud and AI Development Act row rests on the Council progress report of 26 November 2026 (16007/26): a target for adoption in Q4 2027 set in the "One Europe, One Market" roadmap of 24 April 2026, a first partial Presidency compromise, no Council position, and a Parliament position planned for 27 April 2027. Adoption in Q4 2027 is *speculation* by the rule above, because neither co-legislator has a position; Parliament's planned position is *expected*, on its own plan ([2283, General Secretariat of the Council of the European Union, 2026](29_references.md#source-2283)).

The book's reading: four clocks must be kept apart. Reporting duties follow operation, so a late reporting rule cannot delay a building. Transposition and Commission reports are the law's own clock: when late they leave a design under uncertainty, as with Article 26(6) in Sweden. The pre-construction analysis is a planning-stage duty: Article 26(7)(d) requires Member States to ensure a cost-benefit analysis when a data centre above 1 MW is newly planned or substantially refurbished; in Sweden it binds an operator only through the bill (*expected* if adopted as proposed), which makes the duty to use the heat conditional on it; no duration of that analysis was measured. Permitting and grid connection are the clock that can delay a facility, with the pre-construction analysis ahead of them.

Five duties on institutions with a date set in an instrument were checked; those verified, not a sample, so no rate is drawn. All were late or are pending. The first rating delegated act, due on 31 December 2023, was adopted on 14 March 2024, about two and a half months late. The Commission's Article 12(5) report, due by 15 May 2025, was issued on 21 September 2026, about 16 months late. Sweden's NIS 2 law came into force on 15 January 2026 against 17 October 2024, about 15 months late; Lag (2025:570) on Article 12 reporting on 1 July 2025 against 15 May 2024, about 13.5 months late; and Sweden's transposition of Article 26(6) was still pending on 4 December 2026, more than 13 months after its date. The omnibus moved the AI Act's Annex III high-risk date from 2 August 2026 to 2 December 2027, a legislative postponement and not lateness. Duties that apply of their own force took effect on their dates (a legal date, not compliance) ([2225, European Union, 2023](29_references.md#source-2225)) ([2228, European Commission, 2026](29_references.md#source-2228)) ([2233, Sveriges riksdag, 2025](29_references.md#source-2233)) ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)) ([2202, European Union, 2026](29_references.md#source-2202)).

On permitting the evidence is weaker. The AI Continent Action Plan says that the time for a permit and the related environmental authorisations for a data centre in Europe "often lies upwards of 48 months", the Commission's statement and not an independent measurement ([2285, European Commission, 2025](29_references.md#source-2285)). Svenska kraftnät's report of 29 April 2026 describes allocation of transmission capacity mainly in the order of complete applications and says connection lead times "in many cases remain significant" (the book's translation), without a duration for data centres ([2297, Svenska kraftnät, 2026](29_references.md#source-2297)). The proposed Cloud and AI Development Act would cap permit-granting in acceleration zones at 12 months from a comprehensive application (Article 13), while the Presidency compromise would lengthen the date of application from twelve to eighteen months after entry into force ([2282, European Commission, 2026](29_references.md#source-2282)) ([2283, General Secretariat of the Council of the European Union, 2026](29_references.md#source-2283)).

The book's reading on T3: the claim compares the time of buildings with the time of chips, and the chapter holds no chip cadence and no measured time for the pre-construction analysis, permitting or connection. T3 is therefore open, as is whether law, and not grid capacity, power, or supply, is the binding constraint.

## Proposition 6: the security instruments split the object

**Proposition 6.** The security instruments split the object: NIS 2 covers the operator and its cloud service, the Cyber Resilience Act the product, and servers and GPUs are not listed CRA categories. Supplier diversification is a criterion to document for providers in scope, not a duty.

NIS 2 lists cloud computing service providers and data centre service providers in point 8 of Annex I (Articles 6(30) and 6(31) define them). Whether a rented GPU cluster is a cloud computing service the text does not settle (the book's reading). It applies to Annex I entities that are at least medium-sized (Article 2(1)), under the Member State of their main establishment (Article 26(1)(b)) ([2275, European Union, 2022](29_references.md#source-2275)). Article 21(1) requires appropriate and proportionate measures; Article 21(2) bases them on an all-hazards approach covering "the physical environment of those systems" and lists ten minimum areas, among them supply chain security (point (d), limited to direct suppliers). Implementing Regulation (EU) 2024/2690 adds, for cloud and data-centre providers, supplier-selection criteria that include "the ability of the relevant entities to diversify sources of supply and limit vendor lock-in, where applicable" (Annex 5.1.2(d)) ([2278, European Commission, 2024](29_references.md#source-2278)). That is where T5 enters the law, as a criterion to document for an entity class and not an obligation to diversify, so T5 is open on this evidence. The January 2026 NIS 2 simplification proposal is at committee stage, so Article 21 stands as adopted ([2293, European Parliament, 2026](29_references.md#source-2293)).

The Cyber Resilience Act defines a product with digital elements to include its remote data-processing solutions (Article 3(1) and (2)), and recital 12 (interpretive) leaves cloud services to NIS 2. No category in Annex III or Annex IV is a server or a GPU, and the technical descriptions in Implementing Regulation (EU) 2025/2392 define neither ("servers" appears there only in other senses) ([2280, European Union, 2024](29_references.md#source-2280)) ([2281, European Commission, 2025](29_references.md#source-2281)). For the buyer, the server is a product with digital elements under the general requirements: a support period of at least five years (Article 13(8)), a stated end of support (13(19)), and a software bill of materials (Annex I Part II). Article 14 requires an early warning within 24 hours for actively exploited vulnerabilities and has applied since 11 September 2026 through the ENISA Single Reporting Platform, which is operating (*observable*, E3) ([2292, ENISA, 2026](29_references.md#source-2292)). The main obligations apply from 11 December 2027; Article 69(2) applies them to products placed on the market before 11 December 2027 only if they are substantially modified from that date, but Article 69(3) applies the Article 14 reporting duties to them, so the installed server estate is outside the design requirements and inside the manufacturer's reporting duty, which falls on the manufacturer and not on the buyer. Digital Omnibus effects on the reporting provisions were not settled.

Regulation 2019/424 keeps servers with integrated accelerators and HPC servers outside the idle-power and active-state limits (Annex II points 2.1 and 2.2); its review, due by March 2022, was missed and no revised regulation was found ([2259, European Commission, 2019](29_references.md#source-2259)) ([2264, European Commission, n.d.](29_references.md#source-2264)). Whether data-centre equipment falls within the WEEE exclusion of large-scale fixed installations (Article 2(4)) the text does not answer ([2262, European Union, 2012](29_references.md#source-2262)).

## Proposition 7: reach is territorial for facilities and follows the market for models and products; the burden is not measured

**Proposition 7.** The counter-position is that reporting burdens fall on European operators and not on competitors. This chapter can test reach (who is bound) and not burden (the cost of being bound). On reach the evidence supports it only for compute located outside the Union and for the corporate layer, and much less for the model and product layers; on burden it holds no data, so the claim is untested.

By "competitor" the chapter means an operator or provider outside the Union that sells compute or models into the same market, or trains elsewhere; by "burden" the cost of compliance. The Directive binds a data centre in the Union whoever owns it, so a non-European hyperscaler's Union site is bound; the asymmetry is against compute outside the Union.

Training can move outside the Union, beyond the Directive's duty for data centres "in their territory", and the CSRD reaches a non-European group only through an EU subsidiary above EUR 200 million net turnover where the group exceeds EUR 450 million of turnover in the Union in each of the last two financial years, or through a branch above EUR 200 million (Article 40a of the Accounting Directive); the Commission is only to assess an extension by 30 April 2031 ([2251, European Union, 2013](29_references.md#source-2251)) ([2252, European Union, 2026](29_references.md#source-2252)). National law adds to the Union's: the German Energieeffizienzgesetz sets PUE targets "between 1.2 and 1.3 in the long term" and, in some Member States, reporting thresholds that include 300 kW, where the Union scheme sets a label and no minimum ([2228, European Commission, 2026](29_references.md#source-2228)); the staged limits on a third-party mirror (E5) and a reported 2026 amendment were not verified ([2242, Bundesrepublik Deutschland, 2023](29_references.md#source-2242)). The book's reading: inside Europe, with about 36 % participation and no known consequence for the rest, the duty is carried in practice by the reporting sites; the cost of carrying it was not measured.

The evidence against is in the instruments. The AI Act applies to providers placing general-purpose AI models on the Union market "irrespective of whether those providers are established or located within the Union or in a third country" (Article 2(1)(a)), who, if established in a third country, must appoint an authorised representative keeping the Annex XI documentation for ten years (Article 54), except for open-source models that do not present systemic risk ([2201, European Union, 2024](29_references.md#source-2201)). The Cyber Resilience Act applies to products placed on the Union market, wherever the manufacturer sits. Enforcement evidence is thin: no Article 52(6) list of systemic-risk models was found, and the Commission's FAQ says only that "most of the relevant providers have signed" the Code of Practice ([2207, European Commission, n.d.](29_references.md#source-2207)).

The book's reading, on reach: the facility layer binds a Union site whoever owns it; the corporate layer is territorial; the model and product layers follow the market. Compute rented outside the Union is reached only at the model, by documents on request. No cost data were read, so whether this disadvantages Union operators is not measured.

## Proposition 8: the Swedish statutes set no data-centre timeline or priority, and the general clocks are conditional

**Proposition 8.** In the Swedish statutes read, no provision sets a data-centre-specific timeline or priority. Three general clocks can bind a build: the cost-benefit analysis, which Article 26(7)(d) requires Member States to ensure and which binds a Swedish operator only through the proposed 4 a § if adopted (*expected*); permitting and planning; and Ellagen 4 kap. 5 § on connection within a reasonable time. The order and time of a connection are set by free capacity and by the grid companies' practice, and no duration was measured here.

**Reporting and cybersecurity.** Lag (2025:570), in force from 1 July 2025, requires the owner or manager of a data centre with installed IT power of at least 500 kW to report annually to the Article 12 database (3 §), with orders backed by a fine (7 §) ([2233, Sveriges riksdag, 2025](29_references.md#source-2233)) ([2234, Sveriges riksdag, 2025](29_references.md#source-2234)); the Agency's page (E3) gives 15 May 2026 for completed reporting ([2235, Energimyndigheten, 2026](29_references.md#source-2235)). Cybersäkerhetslag (2025:1506), in force from 15 January 2026, "partly" implements NIS 2 and covers cloud and data-centre providers with their main establishment in Sweden if at least medium-sized (1 kap. 1, 7 §§); reports go within 24 hours, 72 hours, and one month (2 kap. 5, 6, 8 §§) ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)). Both are duties on operation and set no build timeline.

**Environment.** Miljöbalken (1998:808) 2 kap. 2, 3, and 7 §§ bind every operator, and 9 kap. 6 § lets the Government require permits or notification for "miljöfarlig verksamhet" ([2288, Sveriges riksdag, 1998](29_references.md#source-2288)). Miljöprövningsförordningen (2013:251) has no entry for data centres (a text search finds nothing); generic entries that can reach one are combustion plants (21 kap. 8 to 11 §§: permit above 20 MW, notification above 500 kW) and heat pumps or cooling plants above 10 MW (21 kap. 16 §). Emergency-only backup engines are excluded from the notification duty but not, in the text read, from the permit entries ([2289, Sveriges regering, 2013](29_references.md#source-2289)).

**Planning and grid.** Plan- och bygglagen (2010:900) has the municipality test land suitability with a detaljplan (4 kap. 2 §) and requires bygglov for a new building (9 kap. 3 §); it names no data centres ([2290, Sveriges riksdag, 2010](29_references.md#source-2290)). Ellagen (1997:857) 4 kap. 1 § obliges a grid concession holder to connect an installation on objective, non-discriminatory, and reasonable terms; 4 kap. 2 § allows departure where there is no free capacity and reinforcement is not socio-economically justified, so the duty is conditional on capacity. 4 kap. 5 § is the one statutory duration: connection within a reasonable time, which may exceed two years "only" if necessary because of the scope and technical design of the connection or for other special reasons; it is general, conditional and has no measured outcome here. A time plan is required (4 kap. 8 §), and distribution network companies must report progress within three months and then quarterly (8 a §). The statute contains no queue rule and nothing specific to data centres ([2291, Sveriges riksdag, 1997](29_references.md#source-2291)). In practice Svenska kraftnät allocates transmission capacity mainly in the order of complete applications, which its report says can block later applicants who could connect sooner ([2297, Svenska kraftnät, 2026](29_references.md#source-2297)).

For the calendar, the statutes read give a data centre a right to a connection on reasonable terms, subject to free capacity, with a time plan, a reasonable-time rule and no priority; the book's reading: for connection the statutes make free capacity the condition (4 kap. 2 §), and whether capacity is the clock that binds was not measured here. The one instrument specific to data centres, Prop. 2026/27:20, is a bill.

## From the instruments to practice

### What follows for the architect

This subsection is the book's own conclusion. First, record who the provider, operator, and manufacturer are for each rack before it is bought. Second, treat the sizes at which a design crosses 500 kW installed IT power (annual reporting) and 1 MW rated energy input at the electricity delivery boundary (cost-benefit analysis on a new build) as parameters in the decision record, with the IT-load equivalents given in Proposition 4. Third, produce joules and cost per token in the organisation, since the law does not. Fourth, require a colocation operator by contract to exchange metered data at the Regulation's boundaries. Fifth, ask at purchase for the stated end of support and a software bill of materials (Chapter 24). Sixth, rely on heat reuse only where a sink and a contract exist (Chapter 19).

### Across the usage modes

The table is the book's reading of which obligations each usage mode drives.

| Usage mode | What it demands of hardware | Obligation made more likely | Who carries it |
|---|---|---|---|
| Mode 0 Ambient AI | Small embedded inference; no site | Product instruments for devices (CRA) | Manufacturer |
| Mode 1 Conversational assistants | Hosted inference at interactive latency | AI Act Chapter V for the model; NIS 2 for the host | Model provider; cloud provider |
| Mode 2 Embedded workplace assistants | Hosted inference inside tools | As Mode 1; the customer's supply-chain duties | Providers; the customer |
| Mode 3 Agentic work tools | Longer tool-using sessions, more tokens per task | Facility duties at the provider; the customer's NIS 2 supply-chain measures | Cloud provider; the customer |
| Mode 4 Built AI applications | Volume inference, possible fine-tuning | Modification criterion of the guidelines if it fine-tunes at scale; facility duties above 500 kW or 1 MW | Organisation as operator or modifier |
| Mode 5 Autonomous production agents | Continuous inference with availability targets | NIS 2 incident clocks; capacity that crosses the facility thresholds | Operator; the customer |

### Practical guide: build a data-centre disclosure record

**Purpose.** Hold in version control the data reported under Directive 2023/1791 Article 12 and Delegated Regulation 2024/1364, with the checks of the other instruments and token-ledger fields that no instrument requires. The format, `DCDR` with identifiers such as DCDR-NR-2201, is this chapter's own illustration.

**Roles.** The facility operator owns the record; the facility manager supplies meter readings, the platform owner supplies server and token counts, legal counsel decides what is confidential, and information security confirms the NIS 2 scope.

**Steps.**

1. Establish scope with three questions and record each answer, marking an unresolved one `unresolved`: is installed IT power at least 500 kW (Article 12), is total rated energy input at the electricity delivery boundary above 1 MW in a new or substantially refurbished plan (Article 26(7)(d)), and does the operator offer data-centre or cloud services to others (NIS 2).
2. Fix the meter points at the Regulation's boundaries: E_IT summed over every UPS connected to IT equipment, E_DC at the input before the supply transfer switchgear, E_REUSE only for energy leaving the boundary, and total water input W_IN (the 2026 act, once in force, replaces potable by freshwater input).
3. Read the meters monthly, sum to the calendar year, and keep the monthly values beside the record.
4. Capture ICT capacity (SERT active-state performance or a defensible equivalent, raw storage petabytes) and, until the 2026 act is in force, data traffic and provisioned bandwidth. Write `null` and a reason where a figure is unavailable.
5. Compute PUE, WUE, ERF, and REF, store inputs and results, and have a second person recompute them.
6. Optionally add the voluntary token-ledger blocks, one per workload class, each at a stated model, precision, context length, and latency target. State how facility energy is allocated to the block (a sub-meter, a stated apportionment, or a site dedicated to one class), because facility energy includes other tenants and non-AI load. The energy boundaries map to the Regulation as the book's reading: `it_at_ups` is E_IT, `wall` is E_DC at the input, and `meter` is a named facility meter with the share of the building it serves stated (Chapter 23). One MWh is 3.6 × 10^9 J.
7. Report by 15 May each year through the national scheme (in Sweden the Energy Agency), after legal counsel has removed trade secrets, and tag the commit.
8. When the 2026 rating act enters into force (*expected*, once published), remove the traffic fields, add the label fields, and tag the change.

**Definition of done.** The record parses; every field holds a value or `null` with a reason; two people have recomputed the indicators; the meter points are named; any token block states its conditions, boundary, allocation method, and grade; the scope answers are signed by the named roles; and the commit is tagged.

```yaml
# DCDR: this chapter's own illustrative format, not an instrument's.
# An excerpt of the long record in Appendix A; the keys are the same.
record: DCDR-NR-2201
as_of: 2026-12-04
reporting_year: 2027            # assumption: first full year of operation
status: planned                 # planned | operating
site:
  type: enterprise              # enterprise | colocation | co-hosting
  member_state: SE
  owner_or_manager: Nordvik Region
scope:
  installed_it_kw: 1200         # assumption: a design case that crosses both thresholds, not a sizing
  rated_energy_input_mw: 1.8    # assumption: 1,200 kW x an design ratio of 1.5, the assumed ratio of total to IT power, at the electricity delivery boundary
  eed_art12_report: true        # installed IT power at least 500 kW
  eed_art26_cba: true           # rated energy input above 1 MW, new build
  nis2_service_provider: unresolved
eed_data:                       # Delegated Regulation 2024/1364
  period: {from: 2027-01-01, to: 2027-12-31}
  energy_mwh:
    e_dc: null                  # input, before transfer switchgear
    e_it: null                  # summed over every UPS connected to IT equipment
    e_reuse: null               # only energy leaving the boundary
    e_res_tot: null
  water_m3: {w_in: null}        # total water input (W_IN)
  heat_c: {waste_heat_temperature: null, set_point_temperature: null}
  utilisation: {power_utilisation: null}
  ict_capacity:
    servers_sert_sum: null      # SERT active state, or equivalent
    storage_raw_pb: null
    traffic_provisioned_gb_s: null   # traffic fields removed once the 2026 act applies
    traffic_eb: {incoming: null, outgoing: null}
  indicators:
    pue: e_dc / e_it
    wue_m3_per_mwh: w_in / e_it
    erf: e_reuse / e_dc
    ref: e_res_tot / e_dc
token_ledger:                   # voluntary: no instrument requires it
  energy_allocation: {method: null, basis: null}   # sub_metering | apportionment | dedicated_site
  blocks:                       # one block per workload class (W1 to W5, Chapter 2)
    - workload: W3
      model: null
      precision: null
      context_tokens: null
      latency_target_ms: null
      tokens_served: null
      tokens_per_s: {per_user: null, per_accelerator: null, per_rack: null}
      joules_per_token: {it_at_ups: null, wall: null, meter: null}   # energy x 3.6e9 / tokens
      euro_per_million_tokens: null
  evidence_grade: null          # E1 to E5, for the weakest input
```

Every `null` is a value to be measured or a reason to be written. The long version is in Appendix A.

### Worked example: obligation registers

*Illustrative. Both organisations are fictional and consistent with `docs/EXAMPLE_ORGANISATIONS.md`. The registers show which provisions apply to the position the profiles describe; nothing here is legal advice.*

**Nordvik Region** has no data centre of its own and a candidate site near a district-heating network (distance and temperature are set in Chapter 25). Its register is conditional on a decision to build.

| Instrument and provision | Applies to Nordvik | Owner (role) | Date and label |
|---|---|---|---|
| Lag (2025:570) 3 §; EED Art 12 | Only if it owns or manages a data centre of 500 kW or more installed IT power; none today | Head of the technical department | Yearly from first operation |
| EED Art 26(7)(d); proposed 4 a § in lagen (2014:268) | A new site above 1 MW at the delivery boundary: cost-benefit analysis, and a duty to reuse if feasible | Head of the technical department; legal counsel | 1 Apr 2027, *expected* if the Riksdag adopts Prop. 2026/27:20 as proposed |
| Cybersäkerhetslag (2025:1506) 2 kap. 3, 5, 6, 8 §§ | The profile treats Nordvik as an essential operator under the Act; whether its platform makes it a provider of data-centre or cloud services is not settled here | Security officer | In force since 15 Jan 2026 |
| Miljöbalken 2 kap. 2, 3, 7 §§; Miljöprövningsförordningen 21 kap. | Duties for every operator; no data-centre entry; combustion and cooling entries by threshold, to check against backup plant and heat pump | Head of the technical department | At planning |
| PBL 4 kap. 2 §, 9 kap. 3 § | Detaljplan and bygglov for a new building, with the municipality | Head of regional planning | At planning |
| Ellagen 4 kap. 1, 2, 5, 8 §§ | Request for connection; connection within a reasonable time (more than two years only for special reasons); time plan from the grid company; connection subject to free capacity | Head of the technical department | At planning |
| AI Act Arts 51, 53 | Not a provider of a general-purpose AI model on the profile's facts; 1,000 H100-hours of fine-tuning (assumed) is 1.8 × 10^21 FLOP at the assumptions above, about one nineteenth of 3.3 × 10^22 | Legal counsel | Re-check if fine-tuning scales |
| CADA Art 30(2) and (3), proposed | Public bodies would have to use services recognised at Union assurance level 1 or higher, and level 2, 3 or 4 where their activities contribute to public order; proposal only | Procurement | Proposal; no decision (*speculation* on timing) |

**Hansa Mutual** runs cloud inside the Union, colocation space in Germany, and a research cluster, and has entities outside the Union.

| Instrument and provision | Applies to Hansa | Owner (role) | Date and label |
|---|---|---|---|
| EED Art 12; Delegated Regulation 2024/1364 | The colocation operator reports for its data centre; Hansa as tenant supplies IT-side data, which colocation operators often cannot obtain; German implementing law not verified here | Third-party risk manager; procurement | Yearly, 15 May |
| AI Act Arts 51 to 53 | A hypothetical 512 accelerators at the assumptions above for 90 days reach about 2.0 × 10^24 FLOP, five times below 10^25 and twenty times above the indicative 10^23; whether a model used only internally is "placed on the market" is not settled by the sources read | Head of Group Quantitative Research; legal counsel | Re-estimate before each run |
| NIS 2 Art 26(1)(b) | For a cloud provider serving Hansa, jurisdiction follows the provider's main establishment in the Union (Article 26(1)(b)); Hansa's own scope under NIS 2 and DORA is a matter for Chapter 23 | Head of security | See Chapter 23 |
| CSRD; revised ESRS E1-7, E1-8, E3-4 | From financial years starting 1 Jan 2027, only above EUR 450 million turnover and 1,000 employees; employees are about 9,500, turnover is not stated in the book; German transposition not verified | Chief actuary; finance | 19 Mar 2027 transposition, *expected* |
| CRA Arts 13(8), 13(19), 14, 69(3) | For servers placed on the market from 11 Dec 2027, ask for the stated end of support and a software bill of materials; the manufacturer's Art 14 reporting already covers the installed estate | Procurement | 11 Dec 2027, *expected* |
| Entities outside the Union | The Directive's duty is territorial; AI Act Art 2(1)(a) reaches providers wherever they sit; export-control review is separate (*AI Export Control*) | Compliance | Separate arrangement |

### Nordvik Region and Hansa Mutual

For Nordvik the register shows when a site would start to carry duties: annual reporting at 500 kW of installed IT power, the cost-benefit analysis at 1 MW at the delivery boundary and, if the bill is adopted and the analysis shows feasibility, a duty to use the heat. The nearby district-heating network makes a feasibility finding more likely, and the first dates lie with the municipality, the county board, and the grid company, so a plan for 2027 starts with applications (an assumption of this example).

For Hansa the register shows who holds which data: the German colocation operator reports for the building, and Hansa holds the IT-side facts and token counts that no instrument requires. The research cluster is where Hansa could meet the AI Act's compute criteria, so the estimate belongs before a run.

## Summary

In the instruments read, the law reaches AI hardware through the model, the facility, and the product, with the provider, the operator, and the manufacturer as addressees, and almost never names the chip. The AI Act's compute threshold counts cumulative training operations, which a provider can estimate in advance; the book's arithmetic gives 5.6 × 10^6 H100-hours for 10^25 FLOP at the Commission's example inputs (dense BF16 peak, utilisation 0.5), about half that at the dense FP8 peak, and utilisation alone moves the answer by more than the permitted error. The facility and corporate regimes measure energy, water, heat, and the organisation; no instrument read measures per token, per FLOP, or per inference, so any disclosure of the **token ledger** is voluntary, and the record in this chapter joins the building's energy to the organisation's own count.

For **T3**, the chapter holds no chip cadence and no measured time for the pre-construction analysis, permitting or grid connection, so T3 is open and so is the **binding constraint**. Each of the five institutional duties checked was late or is pending against its own date (duties with a date set in an instrument, verified here, no rate drawn), which is a finding about the law and not about buildings, since reporting follows operation. For **T4**, Article 26(6) is conditional on feasibility, the Swedish Government and the Commission read it differently, and the text read does not settle which reading the Directive supports. The reuse data (67 data centres, about 1.8 % of heat) come from a partial sample, so T4 is open. For **T5**, NIS 2 and its implementing regulation make diversification a criterion to document for providers in scope, not a duty, so T5 is open.

The counter-position, that reporting burdens fall on European operators and not on competitors, is answered on reach only: the facility layer binds a Union site whoever owns it, so the asymmetry is limited to compute outside the Union, and the model and product layers follow the market; the burden itself was not measured. The evidence is E2 for the instruments and weaker where a regulator's page, trade press, or an NGO analysis is the only source. Chapters 23 and 24 use the controls, dates, and thresholds.

## Sources

1. **Nordqvist, G.** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G.** *AI Environment.* The Transformed Architecture. ([14, Nordqvist, 2026](29_references.md#source-14))
3. **Nordqvist, G.** *AI Export Control.* The Transformed Architecture. ([15, Nordqvist, 2026](29_references.md#source-15))
4. **European Union.** *Regulation (EU) 2024/1689 of the European Parliament and of the Council laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union. ([2201, European Union, 2024](29_references.md#source-2201))
5. **European Union.** *Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI).* Official Journal of the European Union, OJ L, 2026/1744, 24.7.2026. ([2202, European Union, 2026](29_references.md#source-2202))
6. **European Commission.** *Commission Guidelines on the scope of the obligations for providers of general-purpose AI models established by Regulation (EU) 2024/1689 (AI Act), Communication C(2025) 7719 final, Brussels, 19.11.2025.* European Commission. ([2203, European Commission, 2025](29_references.md#source-2203))
7. **European Commission, AI Office.** *General-Purpose AI Code of Practice, Safety and Security Chapter (final version, 10 July 2025).* European Commission. ([2204, European Commission, 2025](29_references.md#source-2204))
8. **European Commission, AI Office.** *General-Purpose AI Code of Practice, Transparency Chapter (final version, 10 July 2025).* European Commission. ([2205, European Commission, 2025](29_references.md#source-2205))
9. **Hooker, S.** *On the limitations of compute thresholds as a governance strategy.* arXiv:2407.05694 [cs.AI], v1 8 July 2024, v2 30 July 2024. ([2206, Hooker, 2024](29_references.md#source-2206))
10. **European Commission, AI Act Service Desk.** *Commission's enforcement powers related to AI Act obligations for providers of the most advanced models (FAQ).* European Commission. ([2207, European Commission, n.d.](29_references.md#source-2207))
11. **European Parliament and Council of the European Union.** *Directive (EU) 2023/1791 of 13 September 2023 on energy efficiency and amending Regulation (EU) 2023/955 (recast).* Official Journal of the European Union, L 231, 20.9.2023. ([2225, European Union, 2023](29_references.md#source-2225))
12. **European Commission.** *Commission Delegated Regulation (EU) 2024/1364 of 14 March 2024 on the first phase of the establishment of a common Union rating scheme for data centres.* Official Journal of the European Union, 17.5.2024. ([2226, European Commission, 2024](29_references.md#source-2226))
13. **European Commission.** *Commission Recommendation (EU) 2024/2395 of 2 September 2024 setting out guidelines for the interpretation of Article 26 of Directive (EU) 2023/1791 as regards the heating and cooling supply.* Official Journal of the European Union, 9.9.2024. ([2227, European Commission, 2024](29_references.md#source-2227))
14. **European Commission.** *Report from the Commission to the European Parliament and the Council on the energy efficiency of data centres in the EU, COM(2026) 500 final, 21 September 2026.* Council of the European Union document 13443/26. ([2228, European Commission, 2026](29_references.md#source-2228))
15. **European Commission.** *Commission Delegated Regulation (EU).../... of 21.9.2026 supplementing Directive (EU) 2023/1791 and amending Delegated Regulation (EU) 2024/1364 as regards the establishment of a common Union rating scheme for data centres, C(2026) 3472 final (adopted, in scrutiny).* Council of the European Union document 13444/26. ([2229, European Commission, 2026](29_references.md#source-2229))
16. **European Commission.** *Annexes 1 to 3 to the Commission Delegated Regulation supplementing Directive (EU) 2023/1791 as regards the establishment of a common Union rating scheme for data centres, C(2026) 3472 final.* Council of the European Union document 13444/26 ADD 1. ([2230, European Commission, 2026](29_references.md#source-2230))
17. **European Commission, Directorate-General for Energy.** *Energy performance of data centres.* Publisher: European Commission. ([2232, European Commission, 2026](29_references.md#source-2232))
18. **Sveriges riksdag.** *Lag (2025:570) om offentliggörande av information om datacenters energiprestanda.* Svensk författningssamling. ([2233, Sveriges riksdag, 2025](29_references.md#source-2233))
19. **Sveriges riksdag.** *Förordning (2025:784) med instruktion för Statens energimyndighet.* Svensk författningssamling. ([2234, Sveriges riksdag, 2025](29_references.md#source-2234))
20. **Energimyndigheten.** *Data centre energy performance reporting.* Statens energimyndighet. ([2235, Energimyndigheten, 2026](29_references.md#source-2235))
21. **Regeringen.** *Energieffektivitet i företag och i fjärrvärme- och fjärrkylesektorn* (Prop. 2026/27:20, 19 November 2026). Regeringskansliet. ([2236, Regeringen, 2026](29_references.md#source-2236))
22. **Sveriges riksdag.** *Lag (2014:268) om vissa kostnads-nyttoanalyser på energiområdet.* Svensk författningssamling. ([2237, Sveriges riksdag, 2014](29_references.md#source-2237))
23. **Acton, M., Booth, J. and Paci, D.** *2025 Best Practice Guidelines for the EU Code of Conduct on Data Centre Energy Efficiency* (JRC141521, EUR 40267). Publications Office of the European Union, Joint Research Centre. ([2238, Acton et al., 2025](29_references.md#source-2238))
24. **Adams, C.** *What we've learned about the sustainability of data centres in Europe from the EED.* Green Web Foundation. ([2239, Adams, 2025](29_references.md#source-2239))
25. **Dees, M.** *New EU rules stall due to lack of data center data.* Techzine Global. ([2240, Dees, 2026](29_references.md#source-2240))
26. **Bundesrepublik Deutschland.** *Gesetz zur Steigerung der Energieeffizienz in Deutschland (Energieeffizienzgesetz, EnEfG) vom 13. November 2023, § 11 und § 12* (third-party mirror; the official text at gesetze-im-internet.de could not be opened). ([2242, Bundesrepublik Deutschland, 2023](29_references.md#source-2242))
27. **European Parliament and Council.** *Directive 2013/34/EU on the annual financial statements, consolidated financial statements and related reports of certain types of undertakings (Accounting Directive), consolidated version of 2026-03-18.* Official Journal of the European Union. ([2251, European Union, 2013](29_references.md#source-2251))
28. **European Parliament and Council.** *Directive (EU) 2026/470 of the European Parliament and of the Council of 24 February 2026 amending Directives 2006/43/EC, 2013/34/EU, (EU) 2022/2464 and (EU) 2024/1760 as regards certain corporate sustainability reporting requirements and certain corporate sustainability due diligence requirements.* Official Journal of the European Union, OJ L, 26.2.2026. ([2252, European Union, 2026](29_references.md#source-2252))
29. **European Commission.** *Commission Delegated Regulation (EU) 2026/1563 of 3 July 2026 amending Delegated Regulation (EU) 2023/2772 as regards the simplification of certain sustainability reporting standards.* Official Journal of the European Union, OJ L, 21.9.2026. ([2255, European Commission, 2026](29_references.md#source-2255))
30. **Regeringen.** *Lättnader i kraven på hållbarhetsrapportering, Prop. 2026/27:21, 19 November 2026.* Regeringskansliet. ([2256, Regeringen, 2026](29_references.md#source-2256))
31. **European Commission.** *Commission Delegated Regulation (EU) 2021/2139 (EU Taxonomy Climate Delegated Act), consolidated version of 2026-01-01, Annex I section 8.1.* Official Journal of the European Union. ([2257, European Commission, 2021](29_references.md#source-2257))
32. **European Commission.** *Commission Regulation (EU) 2019/424 laying down ecodesign requirements for servers and data storage products, consolidated version of 2021-05-01.* Official Journal of the European Union. ([2259, European Commission, 2019](29_references.md#source-2259))
33. **European Parliament and Council.** *Regulation (EU) 2024/1781 establishing a framework for the setting of ecodesign requirements for sustainable products (ESPR).* Official Journal of the European Union. ([2260, European Union, 2024](29_references.md#source-2260))
34. **European Parliament and Council.** *Directive 2012/19/EU on waste electrical and electronic equipment (WEEE), consolidated version of 2024-04-08.* Official Journal of the European Union. ([2262, European Union, 2012](29_references.md#source-2262))
35. **European Commission.** *Ecodesign/Energy Labelling Review: Servers and data storage products.* Energy Efficient Products portal. ([2264, European Commission, n.d.](29_references.md#source-2264))
36. **European Parliament and Council of the European Union.** *Directive (EU) 2022/2555 of 14 December 2022 on measures for a high common level of cybersecurity across the Union (NIS 2 Directive).* Official Journal of the European Union, L 333. ([2275, European Union, 2022](29_references.md#source-2275))
37. **Sveriges riksdag.** *Cybersäkerhetslag (2025:1506).* Svensk författningssamling, issued 11 December 2025. ([2276, Sveriges riksdag, 2025](29_references.md#source-2276))
38. **Sveriges regering.** *Cybersäkerhetsförordning (2025:1507).* Svensk författningssamling, issued 11 December 2025. ([2277, Sveriges regering, 2025](29_references.md#source-2277))
39. **European Commission.** *Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024 laying down rules for the application of Directive (EU) 2022/2555 as regards technical and methodological requirements of cybersecurity risk-management measures and further specification of the cases in which an incident is considered to be significant with regard to DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers, managed security service providers, providers of online market places, of online search engines and of social networking services platforms, and trust service providers.* Official Journal of the European Union, L, 18.10.2024. ([2278, European Commission, 2024](29_references.md#source-2278))
40. **European Parliament and Council of the European Union.** *Regulation (EU) 2024/2847 of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act).* Official Journal of the European Union, L, 20.11.2024. ([2280, European Union, 2024](29_references.md#source-2280))
41. **European Commission.** *Commission Implementing Regulation (EU) 2025/2392 of 28 November 2025 on the technical description of the categories of important and critical products with digital elements pursuant to Regulation (EU) 2024/2847.* Official Journal of the European Union, L, 1.12.2025. ([2281, European Commission, 2025](29_references.md#source-2281))
42. **European Commission.** *Proposal for a Regulation of the European Parliament and of the Council establishing a framework of measures for strengthening Europe’s cloud and AI ecosystem (Cloud and AI Development Act), COM(2026) 502 final, 2026/0138 (COD).* Brussels, 3 June 2026. ([2282, European Commission, 2026](29_references.md#source-2282))
43. **General Secretariat of the Council of the European Union.** *Proposal for a Regulation establishing a framework of measures for strengthening Europe's cloud and AI ecosystem (Cloud and AI Development Act): Progress report, document 16007/26.* Council of the European Union, 26 November 2026. ([2283, General Secretariat of the Council of the European Union, 2026](29_references.md#source-2283))
44. **European Commission.** *AI Continent Action Plan, COM(2025) 165 final.* Communication to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions, 9 April 2025. ([2285, European Commission, 2025](29_references.md#source-2285))
45. **Sveriges riksdag.** *Miljöbalk (1998:808).* Svensk författningssamling, current to SFS 2026:2125. ([2288, Sveriges riksdag, 1998](29_references.md#source-2288))
46. **Sveriges regering.** *Miljöprövningsförordning (2013:251).* Svensk författningssamling, current to SFS 2026:943. ([2289, Sveriges regering, 2013](29_references.md#source-2289))
47. **Sveriges riksdag.** *Plan- och bygglag (2010:900).* Svensk författningssamling, current to SFS 2026:1583. ([2290, Sveriges riksdag, 2010](29_references.md#source-2290))
48. **Sveriges riksdag.** *Ellag (1997:857).* Svensk författningssamling, current to SFS 2026:1298. ([2291, Sveriges riksdag, 1997](29_references.md#source-2291))
49. **European Union Agency for Cybersecurity.** *Single Reporting Platform (SRP) under the Cyber Resilience Act.* ENISA. ([2292, ENISA, 2026](29_references.md#source-2292))
50. **European Parliament.** *Procedure file 2026/0012(COD): Amending the NIS 2 Directive as regards simplification measures and alignment with the Cybersecurity Act 2.* Legislative Observatory. ([2293, European Parliament, 2026](29_references.md#source-2293))
51. **NVIDIA.** *NVIDIA H100 Tensor Core GPU* (product page with specifications). NVIDIA Corporation. ([2296, NVIDIA, 2026](29_references.md#source-2296))
52. **Svenska kraftnät.** *Se över anslutningsprocessen till elsystemet och tillträdet till elmarknaden* (report, Svk 2025/5008, 29 April 2026). Affärsverket svenska kraftnät. ([2297, Svenska kraftnät, 2026](29_references.md#source-2297))
53. **Sastry, G., Heim, L., Belfield, H. et al.** *Computing Power and the Governance of Artificial Intelligence.* arXiv:2402.08797, 13 February 2024. ([2298, Sastry et al., 2024](29_references.md#source-2298))

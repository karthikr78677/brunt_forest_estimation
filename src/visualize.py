




# import os
# import numpy as np
# import matplotlib.pyplot as plt


# def visualize(nbr_before, nbr_after, dnbr, severity):

#     os.makedirs("output/images", exist_ok=True)

#     # -----------------------------
#     # NBR BEFORE
#     # -----------------------------
#     plt.figure(figsize=(6, 6))
#     plt.imshow(nbr_before, cmap="RdYlGn")
#     plt.title("NBR Before")
#     plt.colorbar()
#     plt.savefig("output/images/nbr_before.png", dpi=300)
#     plt.close()


#     # -----------------------------
#     # NBR AFTER
#     # -----------------------------
#     plt.figure(figsize=(6, 6))
#     plt.imshow(nbr_after, cmap="RdYlGn")
#     plt.title("NBR After")
#     plt.colorbar()
#     plt.savefig("output/images/nbr_after.png", dpi=300)
#     plt.close()


#     # -----------------------------
#     # dNBR
#     # -----------------------------
#     plt.figure(figsize=(6, 6))
#     plt.imshow(dnbr, cmap="RdBu")
#     plt.title("dNBR")
#     plt.colorbar()
#     plt.savefig("output/images/dnbr.png", dpi=300)
#     plt.close()


#     # -----------------------------
#     # Burn Severity ONLY
#     # -----------------------------
#     cmap = plt.get_cmap("RdYlGn_r", 4)

#     plt.figure(figsize=(6, 6))
#     im = plt.imshow(severity, cmap=cmap, vmin=0, vmax=3)

#     cbar = plt.colorbar(im, ticks=[0, 1, 2, 3])
#     cbar.ax.set_yticklabels(
#         ["Unburned", "Low", "Moderate", "High"]
#     )

#     plt.title("Burn Severity Map")

#     plt.savefig(
#         "output/images/burn_severity.png",
#         dpi=300,
#         bbox_inches="tight"
#     )

#     plt.close()


#     # -----------------------------
#     # Burned analysis (only burned)
#     # -----------------------------
#     burned = severity >= 2

#     plt.figure(figsize=(6, 6))
#     plt.imshow(burned, cmap="gray")
#     plt.title("Burned Area Analysis")
#     plt.savefig(
#         "output/images/burned_analysis.png",
#         dpi=300,
#         bbox_inches="tight"
#     )
#     plt.close()


#     # -----------------------------
#     # Combined figure (optional)
#     # -----------------------------
#     fig, ax = plt.subplots(2, 2, figsize=(12, 12))

#     ax[0, 0].imshow(nbr_before, cmap="RdYlGn")
#     ax[0, 0].set_title("NBR Before")

#     ax[0, 1].imshow(nbr_after, cmap="RdYlGn")
#     ax[0, 1].set_title("NBR After")

#     ax[1, 0].imshow(dnbr, cmap="RdBu")
#     ax[1, 0].set_title("dNBR")

#     im = ax[1, 1].imshow(severity, cmap=cmap, vmin=0, vmax=3)
#     ax[1, 1].set_title("Burn Severity")

#     plt.colorbar(im, ax=ax[1, 1], ticks=[0, 1, 2, 3])

#     plt.savefig(
#         "output/images/combined.png",
#         dpi=300,
#         bbox_inches="tight"
#     )

#     plt.close()



import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def visualize(nbr_before, nbr_after, dnbr, severity, output_folder):
    os.makedirs(output_folder, exist_ok=True)


    # -----------------------------
    # NBR BEFORE
    # -----------------------------
    plt.figure(figsize=(6, 6))
    plt.imshow(nbr_before, cmap="RdYlGn")
    plt.title("NBR Before")
    plt.colorbar()
    plt.savefig(os.path.join(output_folder, "nbr_before.png"), dpi=300)
    plt.close()

    # -----------------------------
    # NBR AFTER
    # -----------------------------
    plt.figure(figsize=(6, 6))
    plt.imshow(nbr_after, cmap="RdYlGn")
    plt.title("NBR After")
    plt.colorbar()
    plt.savefig(os.path.join(output_folder, "nbr_after.png"), dpi=300)
    plt.close()

    # -----------------------------
    # dNBR
    # -----------------------------
    plt.figure(figsize=(6, 6))
    plt.imshow(dnbr, cmap="RdBu")
    plt.title("dNBR")
    plt.colorbar()
    plt.savefig(os.path.join(output_folder, "dnbr.png"), dpi=300)
    plt.close()

    # -----------------------------
    # Burn Severity Map
    # -----------------------------
    cmap = plt.get_cmap("RdYlGn_r", 4)

    plt.figure(figsize=(6, 6))
    im = plt.imshow(severity, cmap=cmap, vmin=0, vmax=3)

    cbar = plt.colorbar(im, ticks=[0, 1, 2, 3])
    cbar.ax.set_yticklabels(["Unburned", "Low", "Moderate", "High"])

    plt.title("Burn Severity Map")

    plt.savefig(
        os.path.join(output_folder, "burn_severity.png"),
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

    # -----------------------------
    # Burned Analysis (binary)
    # -----------------------------
    burned = severity >= 2

    plt.figure(figsize=(6, 6))
    plt.imshow(burned, cmap="gray")
    plt.title("Burned Area Analysis")
    plt.savefig(
        os.path.join(output_folder, "burned_analysis.png"),
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

    # -----------------------------
    # Combined View
    # -----------------------------
    fig, ax = plt.subplots(2, 2, figsize=(12, 12))

    ax[0, 0].imshow(nbr_before, cmap="RdYlGn")
    ax[0, 0].set_title("NBR Before")

    ax[0, 1].imshow(nbr_after, cmap="RdYlGn")
    ax[0, 1].set_title("NBR After")

    ax[1, 0].imshow(dnbr, cmap="RdBu")
    ax[1, 0].set_title("dNBR")

    im = ax[1, 1].imshow(severity, cmap=cmap, vmin=0, vmax=3)
    ax[1, 1].set_title("Burn Severity")

    plt.colorbar(im, ax=ax[1, 1], ticks=[0, 1, 2, 3])

    plt.savefig(
        os.path.join(output_folder, "combined.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()
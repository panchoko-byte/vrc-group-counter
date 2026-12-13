using TMPro;
using UdonSharp;
using UnityEngine;
using VRC.SDK3.StringLoading;
using VRC.SDKBase;

public class VRChatGroupCounter : UdonSharpBehaviour
{
    [Header("Assign a GitHub Pages URL ending in /group-count.txt")]
    [SerializeField] private VRCUrl countUrl;

    [Header("TextMeshPro display")]
    [SerializeField] private TextMeshProUGUI displayText;

    [Header("Refresh interval (seconds)")]
    [SerializeField] private float refreshInterval = 60f;

    [Header("Display title")]
    [SerializeField] private string title = "GROUP MEMBERS";

    private bool requestInProgress;
    private string lastGoodValue = "Loading...";

    private void Start()
    {
        RefreshCount();
    }

    public void RefreshCount()
    {
        if (!requestInProgress)
        {
            requestInProgress = true;
            VRCStringDownloader.LoadUrl(countUrl, this);
        }
    }

    public override void OnStringLoadSuccess(IVRCStringDownload result)
    {
        requestInProgress = false;
        string downloaded = result.Result.Trim();

        if (!string.IsNullOrEmpty(downloaded))
        {
            lastGoodValue = downloaded;
            if (displayText != null)
            {
                displayText.text = title + "\n" + lastGoodValue;
            }
        }

        SendCustomEventDelayedSeconds(nameof(RefreshCount), Mathf.Max(30f, refreshInterval));
    }

    public override void OnStringLoadError(IVRCStringDownload result)
    {
        requestInProgress = false;

        if (displayText != null)
        {
            displayText.text = title + "\n" + lastGoodValue + "\n(Update failed)";
        }

        SendCustomEventDelayedSeconds(nameof(RefreshCount), Mathf.Max(30f, refreshInterval));
    }
}
